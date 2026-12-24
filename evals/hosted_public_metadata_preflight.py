"""Public metadata-only hosted preflight; no model/native observer, package installation or inference."""
import hashlib
import datetime
import email.utils
import selectors
import json
import lzma
import os
from pathlib import Path
import re
import shutil
import sys
import stat
import subprocess
import tempfile
import base64
import time
import urllib.error
import urllib.parse
import urllib.request

IMAGE="docker.io/library/ubuntu@sha256:2cdbdced2e493da98397988c0b9d4da21e8d4e4294a9bda51ee17d2df95e246a"
MANIFEST_SHA=IMAGE.split("@sha256:")[1]
SNAPSHOT="20261215T000000Z"
SUITES=("noble","noble-updates","noble-security")
KEY_FPR="F6ECB3762474EDA9D21B7022871920D1991BC93C"
SEEDS=("g++","binutils","python3","libc6","libstdc++6","libgcc-s1","libgomp1")
META_CAP=32*1024*1024
EXPANDED_CAP=96*1024*1024
OUT_CAP=2*1024*1024
DEADLINE=time.monotonic()+600
RECEIPT=None
RECEIPT_OWNED=None
TOOLS={}
RECEIPT_BYTES=0
RECEIPT_CAP=40*1024*1024
CONTAINER="agenttools-metadata-only"
COMMAND_HOME=None
ALLOWED_HOSTS={"auth.docker.io","registry-1.docker.io","snapshot.ubuntu.com"}

def need(c,m):
    if not c:raise ValueError(m)
def sha(b):return hashlib.sha256(b).hexdigest()
def remain():
    n=DEADLINE-time.monotonic();need(n>0,"WALL_BUDGET");return n
def statfp(a):
    return [a.st_dev,a.st_ino,a.st_mode,a.st_size,a.st_mtime_ns,a.st_ctime_ns,a.st_uid,a.st_gid,a.st_nlink]

def regular_read(p,cap):
    p=Path(p);a=p.lstat();need(stat.S_ISREG(a.st_mode) and p.resolve(strict=True)==p and 0<=a.st_size<=cap,"READ_TYPE_BOUND")
    fd=os.open(p,os.O_RDONLY|os.O_NOFOLLOW|os.O_CLOEXEC)
    try:
        need(statfp(a)==statfp(os.fstat(fd)),"OPEN_IDENTITY")
        with os.fdopen(fd,"rb",closefd=False) as f:b=f.read(cap+1)
        need(len(b)==a.st_size and statfp(a)==statfp(os.fstat(fd))==statfp(p.lstat()),"READ_CUSTODY")
        return b,{"path":str(p),"bytes":len(b),"sha256":sha(b),"fingerprint":statfp(a)}
    finally:os.close(fd)

def receipt_still_owned():
    if RECEIPT is None or RECEIPT_OWNED is None:return False
    try:a=RECEIPT.lstat();return RECEIPT.resolve(strict=True)==RECEIPT and stat.S_ISDIR(a.st_mode) and (a.st_dev,a.st_ino,a.st_uid,stat.S_IMODE(a.st_mode))==RECEIPT_OWNED
    except OSError:return False

def write(p,b):
    global RECEIPT_BYTES
    p=Path(p)
    if RECEIPT is not None and p.is_relative_to(RECEIPT):
        need(p.parent==RECEIPT and receipt_still_owned(),"RECEIPT_FLAT_OWNERSHIP")
        need(RECEIPT_BYTES+len(b)<=RECEIPT_CAP,"PUBLIC_RECEIPT_BOUND")
        RECEIPT_BYTES+=len(b)
    p.parent.mkdir(parents=True,exist_ok=True)
    fd=os.open(p,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW|os.O_CLOEXEC,0o600)
    try:
        with os.fdopen(fd,"wb",closefd=False) as f:f.write(b);f.flush()
        os.fchmod(fd,0o400 if RECEIPT is not None and p.is_relative_to(RECEIPT) else 0o444);os.fsync(fd)
    finally:os.close(fd)
def js(p,o):write(p,(json.dumps(o,sort_keys=True,separators=(",",":"),allow_nan=False)+"\n").encode())
def unique(pairs):
    d={}
    for k,v in pairs:
        need(k not in d,"JSON_DUP");d[k]=v
    return d
def j(b):return json.loads(b,object_pairs_hook=unique)

class DenyRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        raise ValueError("UNPLANNED_REDIRECT")

def get(url,limit,headers=None):
    p=urllib.parse.urlsplit(url)
    need(p.scheme=="https" and p.hostname in ALLOWED_HOSTS and not p.username and not p.password,"URL_SCOPE")
    h={"Accept-Encoding":"identity","User-Agent":"AgentTools-public-metadata-preflight/1"}
    if headers:h.update(headers)
    op=urllib.request.build_opener(urllib.request.ProxyHandler({}),DenyRedirect())
    with op.open(urllib.request.Request(url,headers=h),timeout=min(20,remain())) as res:
        need(res.status==200 and res.geturl()==url,"HTTP_STATUS_URL")
        size=res.headers.get("Content-Length")
        if size is not None:need(int(size)<=limit,"HTTP_SIZE")
        b=bytearray()
        while True:
            remain();chunk=res.read(min(65536,limit+1-len(b)))
            if not chunk:break
            b.extend(chunk);need(len(b)<=limit,"HTTP_BOUND")
        if size is not None:need(len(b)==int(size),"HTTP_LENGTH")
        return bytes(b),dict(res.headers)

def durable_audit(name,obj):
    need(receipt_still_owned(),"AUDIT_RECEIPT_OWNERSHIP")
    js(RECEIPT/name,obj)
    fd=os.open(RECEIPT,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW|os.O_CLOEXEC)
    try:
        st=os.fstat(fd)
        need((st.st_dev,st.st_ino,st.st_uid,stat.S_IMODE(st.st_mode))==RECEIPT_OWNED and receipt_still_owned(),"AUDIT_DIR_IDENTITY")
        os.fsync(fd)
    finally:os.close(fd)

def stream_record(raw,cap):
    prefix=bytes(raw[:cap])
    return {"base64":base64.b64encode(prefix).decode("ascii"),"bytes":len(prefix),
            "sha256":sha(prefix),"overflow":len(raw)>cap}

def cleanup_ok(kind,value,stdout,stderr,rc):
    if type(value) is not str or not re.fullmatch(r"[a-f0-9]{64}",value) or type(rc) is not int:return False
    cid=value.encode("ascii")
    if kind=="rm":return rc==0 and stdout==cid+b"\n" and stderr==b""
    if kind=="inspect":return rc==1 and stdout==b"[]\n" and stderr==b"Error response from daemon: No such container: "+cid+b"\n"
    return False

def cleanup_parser_controls():
    value="a"*64;other="b"*64;ident=value.encode("ascii")
    missing=b"Error response from daemon: No such container: "+ident+b"\n"
    cases=[
        ("rm-exact","rm",value,ident+b"\n",b"",0,True),
        ("missing-exact","inspect",value,b"[]\n",missing,1,True),
        ("wrong-cid-rm","rm",value,other.encode()+b"\n",b"",0,False),
        ("wrong-cid-inspect","inspect",value,b"[]\n",b"Error response from daemon: No such container: "+other.encode()+b"\n",1,False),
        ("wrong-rc-rm","rm",value,ident+b"\n",b"",1,False),
        ("wrong-rc-zero","inspect",value,b"[]\n",missing,0,False),
        ("wrong-rc-two","inspect",value,b"[]\n",missing,2,False),
        ("wrong-rc-signal","inspect",value,b"[]\n",missing,-15,False),
        ("wrong-rc-bool","inspect",value,b"[]\n",missing,True,False),
        ("empty-stdout","inspect",value,b"",missing,1,False),
        ("extra-object","inspect",value,b"[{}]\n",missing,1,False),
        ("extra-stdout","inspect",value,b"[]\n\n",missing,1,False),
        ("extra-stderr","inspect",value,b"[]\n",missing+b"warning\n",1,False),
        ("daemon-unavailable","inspect",value,b"[]\n",b"Cannot connect to the Docker daemon\n",1,False),
        ("ambiguous-prefix","inspect",value,b"[]\n",b"Error response from daemon: multiple IDs found with provided prefix: "+ident+b"\n",1,False),
        ("short-cid","inspect",value[:12],b"[]\n",missing,1,False),
        ("rm-error-stream","rm",value,ident+b"\n",b"warning\n",0,False),
        ("wrong-kind","other",value,b"[]\n",missing,1,False)]
    rows=[]
    for name,kind,cid,out,err,rc,expected in cases:
        actual=cleanup_ok(kind,cid,out,err,rc)
        rows.append({"case":name,"kind":kind,"cid":cid,"stdout":stream_record(out,4096),"stderr":stream_record(err,4096),
                     "rc":rc,"expected":expected,"actual":actual})
    legacy_positive=(1!=0 and not b"[]\n" and b"No such" in missing)
    durable_audit("cleanup-parser-controls.json",{"rows":rows,"legacy_missing_exact_accepts":legacy_positive})
    need(not legacy_positive and all(x["actual"]==x["expected"] for x in rows),"CLEANUP_PARSER_CONTROLS")

def command(argv,limit=OUT_CAP,timeout=60,allow_failure=False,audit=None):
    # Fixed argv only. Bounded exact direct-client capture; no anonymous token in args.
    need(COMMAND_HOME is not None and argv[0] in TOOLS,"COMMAND_HOME_OR_TOOL")
    old=TOOLS[argv[0]];_,now=regular_read(old["path"],64*1024*1024);need(now==old,"TOOL_PRE_CUSTODY")
    argv=[old["path"]]+argv[1:]
    if audit is not None:
        need(audit in {p+"-"+op for p in ("copy","solver") for op in ("rm","inspect")} and limit==4096 and timeout==60 and allow_failure,
             "CLEANUP_AUDIT_SCOPE")
        need(old==TOOLS["docker"] and argv[0]==TOOLS["docker"]["path"],"CLEANUP_AUDIT_TOOL")
        op=audit.split("-")[1];need(argv==[old["path"]]+(["rm",argv[-1]] if op=="rm" else ["container","inspect",argv[-1]])
             and re.fullmatch(r"[a-f0-9]{64}",argv[-1]),"CLEANUP_AUDIT_ARGV")
        durable_audit(audit+"-intent.json",{"argv":argv,"tool_identity":old,"stdout_cap":4096,"stderr_cap":4096,"timeout_seconds":60})
    env={"PATH":"/usr/bin:/bin","LC_ALL":"C","LANG":"C","HOME":str(COMMAND_HOME),"DOCKER_CONFIG":str(COMMAND_HOME/"docker")}
    end=time.monotonic()+min(timeout,remain())
    p=None;rc=None;eof=False;post=None
    sel=selectors.DefaultSelector();buf={"stdout":bytearray(),"stderr":bytearray()};caps={"stdout":limit,"stderr":4096 if audit is not None else 65536}
    def audit_observation(complete,reason):
        if audit is not None:
            durable_audit(audit+"-observation.json",{"argv":argv,"tool_pre_identity":old,"tool_post_identity":post,
                "client_pid":p.pid if p is not None else None,"direct_wait_status":rc,"normal_exit_observed":rc is not None and rc>=0,"observed_poll_status":p.poll() if p is not None else None,
                "stream_eof":eof,"complete":complete,"reason":reason,"stdout":stream_record(buf["stdout"],caps["stdout"]),
                "stderr":stream_record(buf["stderr"],caps["stderr"])})
    try:
        p=subprocess.Popen(argv,stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=subprocess.PIPE,env=env,close_fds=True)
        for k in buf:
            q=getattr(p,k);os.set_blocking(q.fileno(),False);sel.register(q,selectors.EVENT_READ,k)
        while sel.get_map():
            rem=end-time.monotonic();need(rem>0,"COMMAND_TIMEOUT")
            for key,_ in sel.select(min(rem,0.1)):
                k=key.data;chunk=os.read(key.fileobj.fileno(),min(16384,caps[k]+1-len(buf[k])))
                if not chunk:sel.unregister(key.fileobj);continue
                buf[k].extend(chunk);need(len(buf[k])<=caps[k],"COMMAND_OUTPUT_BOUND")
        eof=True
        rem=end-time.monotonic();need(rem>0,"COMMAND_TIMEOUT")
        rc=p.wait(timeout=rem)
        need(allow_failure or rc==0,"COMMAND_NONZERO_"+argv[0])
        _,post=regular_read(old["path"],64*1024*1024);need(post==old,"TOOL_POST_CUSTODY")
        audit_observation(True,None)
        return bytes(buf["stdout"]),bytes(buf["stderr"]),rc
    except BaseException as exc:
        if audit is not None and receipt_still_owned() and not (RECEIPT/(audit+"-observation.json")).exists():
            audit_observation(False,type(exc).__name__)
        raise
    finally:
        sel.close()
        if p is not None:
            try:
                if p.poll() is None:p.kill()
            finally:
                try:p.wait(timeout=2)
                finally:p.stdout.close();p.stderr.close()

def registry():
    authurl="https://auth.docker.io/token?service=registry.docker.io&scope=repository%3Alibrary%2Fubuntu%3Apull"
    a,_=get(authurl,65536);token=j(a)["token"]
    need(type(token) is str and 0<len(token)<16384,"ANON_READ_TOKEN")
    url="https://registry-1.docker.io/v2/library/ubuntu/manifests/sha256:"+MANIFEST_SHA
    raw,h=get(url,65536,{"Authorization":"Bearer "+token,"Accept":"application/vnd.oci.image.manifest.v1+json, application/vnd.docker.distribution.manifest.v2+json"})
    need(sha(raw)==MANIFEST_SHA and {k.lower():v for k,v in h.items()}.get("docker-content-digest","")=="sha256:"+MANIFEST_SHA,"MANIFEST_DIGEST")
    m=j(raw);need(m["schemaVersion"]==2 and m["mediaType"] in ("application/vnd.oci.image.manifest.v1+json","application/vnd.docker.distribution.manifest.v2+json"),"MANIFEST_FORMAT")
    config=m["config"];layers=m["layers"]
    need(type(layers) is list and 0<len(layers)<=8 and all(type(x["size"]) is int and x["size"]>0 for x in layers),"LAYERS")
    need(sum(x["size"] for x in layers)<=64*1024*1024 and 0<config["size"]<=1024*1024,"OCI_BOUND")
    need(all(re.fullmatch(r"sha256:[0-9a-f]{64}",x["digest"]) for x in [config]+layers),"OCI_DIGEST")
    write(RECEIPT/"manifest.json",raw)
    js(RECEIPT/"manifest-receipt.json",{"image":IMAGE,"sha256":sha(raw),"bytes":len(raw),"config":config,"layers":layers})
    return config

def parse_deb822(text):
    rows=[]
    for para in text.split("\n\n"):
        if not para.strip():continue
        fields={};key=None
        for line in para.splitlines():
            if line[:1] in (" ","\t"):
                need(key is not None,"CONTINUATION");fields[key]+="\n"+line
            else:
                k,s,v=line.partition(":");need(bool(s) and bool(re.fullmatch(r"[A-Za-z0-9][-A-Za-z0-9]*",k)) and k not in fields,"FIELD")
                fields[k]=v.strip();key=k
        rows.append(fields)
    return rows

def signed_index(suite,keyring,work,remaining_bytes):
    base="https://snapshot.ubuntu.com/ubuntu/"+SNAPSHOT+"/dists/"+suite+"/"
    raw,_=get(base+"InRelease",256*1024)
    p=work/"repo"/"dists"/suite/"InRelease";write(p,raw)
    clear=p.with_name("Release.clear")
    status,err,rc=command(["gpgv","--keyring",str(keyring),"--status-fd","1","--output",str(clear),str(p)],limit=65536)
    sig=[l.split() for l in status.decode("ascii").splitlines() if l.startswith("[GNUPG:] VALIDSIG ")]
    need(len(sig)==1 and sig[0][2]==KEY_FPR and not any(x in status for x in (b"REVKEYSIG",b"EXPKEYSIG",b"BADSIG",b"ERRSIG",b"NO_PUBKEY")),"ARCHIVE_SIGNATURE")
    clearbytes,clearmeta=regular_read(clear,256*1024)
    rows=parse_deb822(clearbytes.decode("utf-8"));need(len(rows)==1,"RELEASE_RECORD")
    r=rows[0];need(r["Suite"]==suite and r["Codename"]=="noble" and "amd64" in r["Architectures"].split() and "main" in r["Components"].split(),"RELEASE_ID")
    stamp=datetime.datetime.strptime(SNAPSHOT,"%Y%m%dT%H%M%SZ").replace(tzinfo=datetime.timezone.utc)
    need(email.utils.parsedate_to_datetime(r["Date"])<=stamp,"RELEASE_AFTER_SNAPSHOT")
    if r.get("Valid-Until"):
        need(stamp<=email.utils.parsedate_to_datetime(r["Valid-Until"]),"SNAPSHOT_AFTER_VALIDITY")
    relpath="main/binary-amd64/Packages.xz"
    matches=[l.split() for l in r["SHA256"].splitlines() if len(l.split())==3 and l.split()[2]==relpath]
    need(len(matches)==1,"SIGNED_INDEX_ROW");h,n,name=matches[0]
    need(re.fullmatch(r"[a-f0-9]{64}",h) and n.isdigit() and 0<int(n)<=remaining_bytes,"INDEX_ROW")
    compressed,_=get(base+name,int(n));need(len(compressed)==int(n) and sha(compressed)==h,"INDEX_DIGEST")
    write(work/"repo"/"dists"/suite/name,compressed)
    dec=lzma.LZMADecompressor(format=lzma.FORMAT_XZ,memlimit=64*1024*1024)
    data=dec.decompress(compressed,max_length=EXPANDED_CAP)
    need(dec.eof and not dec.unused_data and len(data)<EXPANDED_CAP,"INDEX_EXPANSION_BOUND")
    rows=parse_deb822(data.decode("utf-8"))
    need(len(rows)<=100000,"INDEX_ROWS")
    write(RECEIPT/(suite+"-InRelease"),raw)
    write(RECEIPT/(suite+"-Packages.xz"),compressed)
    js(RECEIPT/(suite+"-signature.json"),{"suite":suite,"InRelease_sha256":sha(raw),"InRelease_bytes":len(raw),
       "clear_sha256":sha(clearbytes),"signer_fingerprint":KEY_FPR,"gpgv_status":status.decode("ascii"),
       "gpgv_stderr":err.decode("utf-8",errors="replace"),"release_date":r.get("Date"),"valid_until":r.get("Valid-Until"),
       "index_sha256":h,"index_bytes":len(compressed),"index_rows":len(rows),"expanded_bytes":len(data)})
    return rows,len(compressed)

def receipt_path():
    root=Path(os.environ["RUNNER_TEMP"]);need(root.is_absolute() and root.resolve(strict=True)==root and root.is_dir() and root.lstat().st_uid==os.geteuid(),"RUNNER_TEMP")
    checkout=Path(os.environ["GITHUB_WORKSPACE"]);need(checkout.is_absolute() and checkout.resolve(strict=True)==checkout and checkout.is_dir(),"CHECKOUT")
    need(not root.is_relative_to(checkout) and not checkout.is_relative_to(root),"CHECKOUT_OVERLAP")
    run=os.environ["GITHUB_RUN_ID"];attempt=os.environ["GITHUB_RUN_ATTEMPT"]
    need(re.fullmatch(r"[0-9]+",run) and attempt=="1","RUN_ID")
    return root/("agenttools-public-metadata-"+run+"-"+attempt)

def main():
    global COMMAND_HOME,RECEIPT,RECEIPT_OWNED
    COMMAND_HOME=Path(tempfile.mkdtemp(prefix="agenttools-hosted-command-home-"))
    (COMMAND_HOME/"docker").mkdir(mode=0o700)
    target=receipt_path();target.mkdir(mode=0o700)
    rstat=target.lstat();need(target.resolve(strict=True)==target and stat.S_ISDIR(rstat.st_mode) and stat.S_IMODE(rstat.st_mode)==0o700 and rstat.st_uid==os.geteuid(),"OWNED_RECEIPT")
    RECEIPT=target;RECEIPT_OWNED=(rstat.st_dev,rstat.st_ino,rstat.st_uid,stat.S_IMODE(rstat.st_mode))
    js(RECEIPT/"owned-marker.json",{"run_id":os.environ["GITHUB_RUN_ID"],"attempt":"1","owner_uid":os.geteuid(),"dev":rstat.st_dev,"ino":rstat.st_ino,"source_sha256":sha(regular_read(Path(__file__).resolve(),128*1024)[0])})
    js(RECEIPT/"scope.json",{"status":"METADATA_ONLY","no_model":True,"no_inference":True,"no_packages_installed":True,
        "snapshot":SNAPSHOT,"image":IMAGE,"seeds":SEEDS})
    provider={k:os.environ.get(k) for k in ("GITHUB_REPOSITORY","GITHUB_SHA","GITHUB_RUN_ID","GITHUB_RUN_ATTEMPT","RUNNER_OS","RUNNER_ARCH","ImageOS","ImageVersion")}
    need(provider["GITHUB_REPOSITORY"]=="MarketingPip/AgentTools" and provider["GITHUB_RUN_ATTEMPT"]=="1"
         and provider["RUNNER_OS"]=="Linux" and provider["RUNNER_ARCH"]=="X64" and provider["ImageVersion"],"RUNNER_PROVIDER")
    js(RECEIPT/"runner-observation.json",provider)
    toolrecords={}
    for name,p in (("python","/usr/bin/python3"),("docker","/usr/bin/docker"),("gpgv","/usr/bin/gpgv")):
        path=Path(p).resolve(strict=True);need(path.parent==Path("/usr/bin"),"HOST_TOOL_LOCATION")
        _,meta=regular_read(path,64*1024*1024)
        toolrecords[name]=dict(meta)
        if name!="python":TOOLS[name]=meta
        else:need(Path(sys.executable).resolve(strict=True)==path,"PYTHON_LAUNCH_ID")
    for name,args in (("docker",["docker","--version"]),("gpgv",["gpgv","--version"])):
        a,b,_=command(args,limit=65536);toolrecords[name]["version_stdout"]=a.decode("utf-8",errors="replace")
        toolrecords[name]["version_stderr"]=b.decode("utf-8",errors="replace")
    toolrecords["python"]["version"]=sys.version
    js(RECEIPT/"host-tool-observation.json",toolrecords)
    need(toolrecords["docker"]["version_stdout"]=="Docker version 28.0.4, build b8034c0\n" and toolrecords["docker"]["version_stderr"]=="","CLEANUP_DOCKER_CLI_VERSION")
    da,de,drc=command(["docker","version","--format","{{json .Server}}"],limit=4096,allow_failure=True)
    durable_audit("docker-server-dialect.json",{"stdout":stream_record(da,4096),"stderr":stream_record(de,4096),"rc":drc})
    need(drc==0 and not de and len(da)<=4096,"CLEANUP_DOCKER_SERVER_VERSION")
    server=j(da);need(type(server) is dict and server.get("Version")=="28.0.4" and server.get("Os")=="linux" and server.get("Arch")=="amd64","CLEANUP_DOCKER_SERVER_DIALECT")
    cleanup_parser_controls()
    config=registry()
    command(["docker","pull","--platform","linux/amd64","--quiet",IMAGE],timeout=120)
    raw,_,_=command(["docker","image","inspect",IMAGE],limit=256*1024)
    info=j(raw);need(type(info) is list and len(info)==1,"IMAGE_INSPECT")
    q=info[0];need(q["Id"]==config["digest"] and q["Os"]=="linux" and q["Architecture"]=="amd64"
         and any(x.endswith("@sha256:"+MANIFEST_SHA) for x in q["RepoDigests"]),"LOCAL_IMAGE_ID")
    js(RECEIPT/"image-inspect-receipt.json",{"id":q["Id"],"os":q["Os"],"architecture":q["Architecture"],"repo_digests":q["RepoDigests"],"rootfs":q["RootFS"]})
    work=Path(tempfile.mkdtemp(prefix="agenttools-hosted-metadata-"))
    owned=None;solver=None;copy_cleanup_attempted=False;solver_cleanup_attempted=False
    copycid=work/"copy.cid";solvercid=work/"solver.cid"
    def cid(path):
        b,_=regular_read(path,128);value=b.decode("ascii").strip()
        need(re.fullmatch(r"[a-f0-9]{64}",value),"CID_FORMAT");return value
    def inspect_owned(value,name):
        a,_,_=command(["docker","container","inspect",value],limit=256*1024)
        o=j(a);need(len(o)==1 and o[0]["Id"]==value and o[0]["Name"]=="/"+name and o[0]["Image"]==config["digest"],"OWNED_CONTAINER_IDENTITY")
        return o[0]["State"]
    def remove_owned(value,name):
        state=inspect_owned(value,name)
        if state["Running"]:
            command(["docker","stop","--time","1",value],limit=65536,timeout=10)
            state=inspect_owned(value,name)
        need(not state["Running"] and state["Status"] in ("created","exited"),"OWNED_CONTAINER_NOT_TERMINAL")
        prefix="copy" if name==CONTAINER else "solver"
        need(name in (CONTAINER,"agenttools-metadata-solver"),"CLEANUP_FIXED_NAME")
        durable_audit(prefix+"-remove-intent.json",{"id":value,"name":"/"+name,"image":config["digest"],
              "terminal_state":state,"tool_identity":TOOLS["docker"],"scope":"only exact owned container"})
        out,err,rc=command(["docker","rm",value],limit=4096,allow_failure=True,audit=prefix+"-rm")
        need(cleanup_ok("rm",value,out,err,rc),"OWNED_RM_NOT_PROVEN")
        a,err,rc=command(["docker","container","inspect",value],limit=4096,allow_failure=True,audit=prefix+"-inspect")
        need(cleanup_ok("inspect",value,a,err,rc),"OWNED_REMOVE_NOT_PROVEN")
        return state
    try:
        js(RECEIPT/"copy-container-intent.json",{"name":CONTAINER,"image":IMAGE,"cidfile_basename":copycid.name})
        raw,_,_=command(["docker","create","--cidfile",str(copycid),"--name",CONTAINER,"--platform","linux/amd64","--network","none",IMAGE,"/bin/false"],limit=65536)
        owned=cid(copycid);need(raw.decode("ascii").strip()==owned and inspect_owned(owned,CONTAINER)["Status"]=="created","OWNED_CONTAINER_ID")
        command(["docker","cp",owned+":/usr/share/keyrings/ubuntu-archive-keyring.gpg",str(work/"ubuntu-archive-keyring.gpg")])
        command(["docker","cp",owned+":/var/lib/dpkg/status",str(work/"dpkg-status")])
        copy_cleanup_attempted=True
        js(RECEIPT/"copy-container-cleanup.json",{"id":owned,"state":remove_owned(owned,CONTAINER),"removed_proven":True});owned=None
        key=work/"ubuntu-archive-keyring.gpg";ks,keymeta=regular_read(key,256*1024);need(bool(ks),"KEYRING_EMPTY")
        status,statusmeta=regular_read(work/"dpkg-status",2*1024*1024)
        js(RECEIPT/"base-metadata-custody.json",{"keyring":keymeta,"status":statusmeta})
        write(RECEIPT/"ubuntu-archive-keyring.gpg",ks);write(RECEIPT/"base-dpkg-status",status)
        allrows=[];total=0;expanded_total=0
        for suite in SUITES:
            rows,n=signed_index(suite,key,work,META_CAP-total);total+=n;need(total<=META_CAP,"AGGREGATE_INDEX_BOUND")
            sigmeta=j((RECEIPT/(suite+"-signature.json")).read_bytes());expanded_total+=sigmeta["expanded_bytes"];need(expanded_total<=256*1024*1024,"AGGREGATE_EXPANDED_BOUND")
            allrows.extend((suite,r) for r in rows)
        installed=[r for r in parse_deb822(status.decode("utf-8")) if r.get("Status")=="install ok installed"]
        # Offline apt simulation using only the exact independently signature-verified metadata.
        # Historical expiration is not disabled: if apt rejects, HOLD.
        local_sources="".join("deb [arch=amd64 signed-by=/usr/share/keyrings/ubuntu-archive-keyring.gpg] file:/metadata "+x+" main\n" for x in SUITES)
        write(work/"repo"/"sources.list",local_sources.encode("ascii"))
        # Fixed shell script inside reviewed disposable image. No package install: update local read-only indices, then simulate.
        solver_script="set -eu\nmkdir -p /tmp/lists/partial /tmp/cache/archives/partial\napt-get -o Dir::Etc::sourcelist=/metadata/sources.list -o Dir::Etc::sourceparts=- -o Dir::State::lists=/tmp/lists -o Dir::Cache=/tmp/cache -o Acquire::Languages=none -o Acquire::By-Hash=false update\nprintf '%s\\n' AGENTTOOLS_SOLVER_BEGIN\napt-get -o Dir::Etc::sourcelist=/metadata/sources.list -o Dir::Etc::sourceparts=- -o Dir::State::lists=/tmp/lists -o Dir::Cache=/tmp/cache -s --no-install-recommends install "+" ".join(SEEDS)
        js(RECEIPT/"solver-container-intent.json",{"name":"agenttools-metadata-solver","image":IMAGE,"cidfile_basename":solvercid.name,"network":"none"})
        plan,planerr,solverrc=command(["docker","run","--cidfile",str(solvercid),"--name","agenttools-metadata-solver","--pull","never","--platform","linux/amd64","--network","none","--read-only","--cap-drop","ALL","--security-opt","no-new-privileges","--tmpfs","/tmp:rw,nosuid,nodev,size=256m","--mount","type=bind,src="+str(work/"repo")+",dst=/metadata,readonly",IMAGE,"/bin/sh","-c",solver_script],limit=OUT_CAP,timeout=120,allow_failure=True)
        solver=cid(solvercid);state=inspect_owned(solver,"agenttools-metadata-solver")
        need(not state["Running"] and state["Status"]=="exited" and state["ExitCode"]==solverrc and not state["OOMKilled"],"SOLVER_TERMINAL")
        solver_cleanup_attempted=True
        js(RECEIPT/"solver-container-cleanup.json",{"id":solver,"terminal":state,"removed_state":remove_owned(solver,"agenttools-metadata-solver"),"removed_proven":True});solver=None
        write(RECEIPT/"apt-offline-plan.txt",plan);write(RECEIPT/"apt-offline-stderr.txt",planerr)
        need(solverrc==0,"SOLVER_NONZERO")
        text=plan.decode("utf-8");need(text.count("AGENTTOOLS_SOLVER_BEGIN\n")==1,"SOLVER_MARKER")
        segment=text.split("AGENTTOOLS_SOLVER_BEGIN\n",1)[1].splitlines()
        summaries=[(i,re.fullmatch(r"(\d+) upgraded, (\d+) newly installed, (\d+) to remove and (\d+) not upgraded\.",line)) for i,line in enumerate(segment)]
        matches=[(i,m) for i,m in summaries if m is not None];need(len(matches)==1,"SOLVER_SUMMARY")
        pos,summary=matches[0];up,new,remove,notup=map(int,summary.groups());need(remove==0,"SOLVER_REMOVAL")
        planned=set();confirmed=set();plan_keys=set();conf_keys=set();plan_names=set();conf_names=set()
        need(not any(line.startswith(("Inst ","Conf ","Remv ","Purg ")) for line in segment[:pos]),"ACTION_BEFORE_SUMMARY")
        for line in segment[pos+1:]:
            if not line.strip():continue
            m=re.fullmatch(r"(Inst|Conf) ([a-z0-9][a-z0-9+.-]*)(?::(amd64|all))?(?: \[[^\]]+\])? \((\S+).*?\[(amd64|all)\]\)(?: \[.*\])?",line)
            need(m is not None,"UNRECOGNIZED_SOLVER_ACTION")
            action,name,explicit,version,arch=m.groups();need(explicit is None or explicit==arch,"SOLVER_ARCH")
            identity=(name,version,arch);dest=planned if action=="Inst" else confirmed
            keys=plan_keys if action=="Inst" else conf_keys;names=plan_names if action=="Inst" else conf_names
            need(identity not in dest and (name,arch) not in keys and name not in names,"SOLVER_DUPLICATE_OR_ARCH_AMBIGUITY")
            dest.add(identity);keys.add((name,arch));names.add(name)
        need(planned==confirmed and len(planned)==up+new,"SOLVER_ACTION_COUNTS")
        # Candidate package ledger for exact base versions and complete simulated install rows.
        wanted=set();base_names=set();basekeys=set()
        for r in installed:
            identity=(r["Package"],r["Version"],r["Architecture"]);key=(identity[0],identity[2])
            need(identity[2] in ("amd64","all") and identity not in wanted and key not in basekeys and identity[0] not in base_names,"BASE_DUPLICATE_OR_ARCH_AMBIGUITY")
            wanted.add(identity);basekeys.add(key);base_names.add(identity[0])
        bybase={(x[0],x[2]):x for x in wanted}
        need(len(bybase)==len(wanted),"BASE_PACKAGE_DUP")
        actual_up=0;actual_new=0
        for row in planned:
            same=[k for k in bybase if k[0]==row[0] and k[1]!=row[2]]
            need(not same,"SOLVER_ARCH_CHANGE")
            key=(row[0],row[2]);prior=bybase.get(key)
            if prior is None:actual_new+=1
            else:
                need(prior[1]!=row[1],"SAME_VERSION_UPGRADE");actual_up+=1
            bybase[key]=row
        need(actual_up==up and actual_new==new,"SOLVER_UPGRADE_NEW_CLASSIFICATION")
        final_ids=set(bybase.values())
        need(all(any(x[0]==seed for x in final_ids) for seed in SEEDS),"SEED_FINAL_MISSING")
        entries=[]
        for suite,r in allrows:
            identity=(r.get("Package"),r.get("Version"),r.get("Architecture"))
            if identity in wanted or identity in planned or (identity[0] in SEEDS and identity[2] in ("amd64","all")):
                fields={k:r.get(k) for k in ("Package","Version","Architecture","Filename","Size","SHA256","Depends","Pre-Depends","Provides","Conflicts","Breaks","Replaces")}
                need(fields["Filename"] and re.fullmatch(r"pool/main/[A-Za-z0-9+._~/-]+\.deb",fields["Filename"]) and
                     all(x not in ("",".","..") for x in fields["Filename"].split("/")) and fields["Size"] and fields["Size"].isdigit() and
                     0<int(fields["Size"])<=128*1024*1024 and fields["SHA256"] and re.fullmatch(r"[a-f0-9]{64}",fields["SHA256"]),"PACKAGE_STANZA")
                entries.append({"suite":suite,**fields})
        observed={(r["Package"],r["Version"],r["Architecture"]) for r in entries}
        missing=sorted((wanted|planned)-observed)
        byid={}
        for e in entries:
            ident=(e["Package"],e["Version"],e["Architecture"])
            if ident not in wanted|planned:continue
            byid.setdefault(ident,set()).add((e["SHA256"],e["Size"],e["Filename"]))
        ambiguous=sorted(k for k,v in byid.items() if len(v)!=1)
        js(RECEIPT/"package-lock-candidates.json",{"seed_names":SEEDS,"base_installed_count":len(wanted),
           "base_installed_identities":sorted(wanted),"simulated_install_rows":sorted(planned),"simulated_confirm_rows":sorted(confirmed),"simulated_final_identities":sorted(final_ids),"summary":{"upgraded":up,"new":new,"remove":remove,"not_upgraded":notup},"signed_candidates":entries,"unmatched_exact_packages":missing,
           "ambiguous_exact_packages":ambiguous,"scope":"signed metadata + offline simulated package plan; no native ABI proof"})
        for name,old in toolrecords.items():
            _,now=regular_read(Path(old["path"]),64*1024*1024);need(now=={k:old[k] for k in ("path","bytes","sha256","fingerprint")},"HOST_TOOL_POST_CUSTODY")
        complete=not missing and not ambiguous
        js(RECEIPT/"result.json",{"status":"PUBLIC_METADATA_LOCK_PENDING_INDEPENDENT_REVIEW" if complete else "HOLD_PACKAGE_METADATA_MISSING_OR_AMBIGUOUS",
           "signed_index_bytes":total,"base_installed":len(wanted),"planned_install":len(planned),"unmatched":len(missing),
           "ambiguous":len(ambiguous),"image_identity_metadata_match":True,"no_model":True,"no_package_install":True,
           "native_abi_and_member_identity_admitted":False})
        return 0 if complete else 2
    finally:
        # Only the exact stopped container owned by this one workflow; no host mutations.
        if owned is None and copycid.exists() and not (RECEIPT/"copy-container-cleanup.json").exists():
            owned=cid(copycid)
        if solver is None and solvercid.exists() and not (RECEIPT/"solver-container-cleanup.json").exists():
            solver=cid(solvercid)
        if owned is not None and not copy_cleanup_attempted:
            copy_cleanup_attempted=True
            js(RECEIPT/"copy-failure-cleanup.json",{"id":owned,"state":remove_owned(owned,CONTAINER),"removed_proven":True})
        elif owned is not None:
            js(RECEIPT/"copy-unknown.json",{"id":owned,"status":"UNKNOWN_CLEANUP_ATTEMPT_ALREADY_MADE"})
        if solver is not None and not solver_cleanup_attempted:
            solver_cleanup_attempted=True
            js(RECEIPT/"solver-failure-cleanup.json",{"id":solver,"state":remove_owned(solver,"agenttools-metadata-solver"),"removed_proven":True})
        elif solver is not None:
            js(RECEIPT/"solver-unknown.json",{"id":solver,"status":"UNKNOWN_CLEANUP_ATTEMPT_ALREADY_MADE"})
        if (RECEIPT/"copy-container-intent.json").exists() and not (RECEIPT/"copy-container-cleanup.json").exists() and not (RECEIPT/"copy-failure-cleanup.json").exists() and not copycid.exists():
            js(RECEIPT/"copy-unknown.json",{"status":"UNKNOWN_NO_DURABLE_CID"})
        if (RECEIPT/"solver-container-intent.json").exists() and not (RECEIPT/"solver-container-cleanup.json").exists() and not (RECEIPT/"solver-failure-cleanup.json").exists() and not solvercid.exists():
            js(RECEIPT/"solver-unknown.json",{"status":"UNKNOWN_NO_DURABLE_CID"})

def validate_log():
    # No artifact storage assumption; emit only independently checkable public metadata receipt.
    d=receipt_path();a=d.lstat()
    need(stat.S_ISDIR(a.st_mode) and stat.S_IMODE(a.st_mode)==0o700 and a.st_uid==os.geteuid() and d.resolve(strict=True)==d,"LOG_DIR")
    def owned_file(p,limit):
        b,m=regular_read(p,limit);f=m["fingerprint"]
        need(stat.S_IMODE(f[2])==0o400 and f[6]==os.geteuid() and f[8]==1,"LOG_FILE_OWNER_MODE_LINK")
        return b,m
    marker,_=owned_file(d/"owned-marker.json",4096);m=j(marker)
    source,_=regular_read(Path(__file__).resolve(),128*1024)
    need(m=={"run_id":os.environ["GITHUB_RUN_ID"],"attempt":"1","owner_uid":os.geteuid(),"dev":a.st_dev,"ino":a.st_ino,"source_sha256":sha(source)},"LOG_MARKER")
    allowed={"owned-marker.json","scope.json","runner-observation.json","host-tool-observation.json","manifest.json","manifest-receipt.json",
             "image-inspect-receipt.json","copy-container-intent.json","copy-container-cleanup.json","copy-failure-cleanup.json","copy-unknown.json",
             "base-metadata-custody.json","ubuntu-archive-keyring.gpg","base-dpkg-status","solver-container-intent.json","solver-container-cleanup.json",
             "solver-failure-cleanup.json","solver-unknown.json","apt-offline-plan.txt","apt-offline-stderr.txt","package-lock-candidates.json","result.json","failure.json"}
    cleanup_names=("cleanup-parser-controls.json","docker-server-dialect.json",*(p+"-remove-intent.json" for p in ("copy","solver")),*(p+"-"+op+"-"+suffix+".json" for p in ("copy","solver") for op in ("rm","inspect") for suffix in ("intent","observation")))
    allowed.update(cleanup_names)
    for suite in SUITES:allowed.update({suite+"-InRelease",suite+"-Packages.xz",suite+"-signature.json"})
    files={};total=0
    for p in sorted(d.iterdir()):
        need(p.name in allowed,"UNEXPECTED_RECEIPT")
        b,meta=owned_file(p,RECEIPT_CAP);total+=len(b);need(total<=RECEIPT_CAP,"LOG_BOUND")
        files[p.name]=(b,meta)
    need(statfp(d.lstat())==statfp(a) and "owned-marker.json" in files,"LOG_DIR_CUSTODY")
    terminal="COMPLETE_METADATA_RECEIPT" if "result.json" in files else "HOLD_NO_COMPLETE_TERMINAL"
    if "failure.json" in files:terminal="HOLD_FAILURE"
    public={}
    selected_names=("scope.json","runner-observation.json","host-tool-observation.json","manifest-receipt.json",
        "image-inspect-receipt.json","copy-container-intent.json","copy-container-cleanup.json","copy-failure-cleanup.json","copy-unknown.json",
        "base-metadata-custody.json","solver-container-intent.json","solver-container-cleanup.json","solver-failure-cleanup.json","solver-unknown.json",
        "result.json","failure.json",*cleanup_names,*(s+"-signature.json" for s in SUITES))
    for name in selected_names:
        if name in files:public[name]=j(files[name][0])
    if "manifest.json" in files:
        public["manifest_base64"]=base64.b64encode(files["manifest.json"][0]).decode("ascii")
    if "package-lock-candidates.json" in files:
        lock=j(files["package-lock-candidates.json"][0])
        identities={tuple(x) for x in lock["base_installed_identities"]+lock["simulated_install_rows"]}
        chosen=[]
        for row in lock["signed_candidates"]:
            if (row["Package"],row["Version"],row["Architecture"]) in identities:
                chosen.append({k:row[k] for k in ("suite","Package","Version","Architecture","Filename","Size","SHA256")})
        public["package-metadata-lock"]={k:v for k,v in lock.items() if k!="signed_candidates"}
        public["package-metadata-lock"]["selected_signed_exact_entries"]=chosen
    for name in ("apt-offline-plan.txt","apt-offline-stderr.txt"):
        if name in files:
            need(len(files[name][0])<=256*1024,"LOG_SOLVER_TEXT_CAP")
            public[name]=files[name][0].decode("utf-8",errors="strict")
    receipt={"status":terminal,"scope":"public metadata only; no inference; no artifact upload",
        "public_source_urls":{"registry_manifest":"https://registry-1.docker.io/v2/library/ubuntu/manifests/sha256:"+MANIFEST_SHA,
          "snapshot_base":"https://snapshot.ubuntu.com/ubuntu/"+SNAPSHOT+"/dists/"},
        "files":{name:{"bytes":len(b),"sha256":meta["sha256"]} for name,(b,meta) in files.items()},
        "selected_public_metadata":public}
    payload=(json.dumps(receipt,sort_keys=True,separators=(",",":"),allow_nan=False)+"\n").encode("ascii")
    need(len(payload)<=1024*1024 and statfp(d.lstat())==statfp(a),"LOG_PAYLOAD_BOUND_OR_DIR_CHANGED")
    print("AGENTTOOLS_PUBLIC_METADATA_RECEIPT "+json.dumps({"bytes":len(payload),"sha256":sha(payload),"encoding":"base64 chunks"},sort_keys=True))
    n=(len(payload)+11999)//12000
    for i in range(n):
        chunk=payload[i*12000:(i+1)*12000]
        print("AGENTTOOLS_PUBLIC_METADATA_CHUNK %d/%d %s"%(i+1,n,base64.b64encode(chunk).decode("ascii")))
    print("AGENTTOOLS_PUBLIC_METADATA_END "+sha(payload))
    return 0

if __name__=="__main__":
    if sys.argv[1:]==["--validate-log"]:raise SystemExit(validate_log())
    if len(sys.argv)!=1:raise SystemExit(2)
    try:raise SystemExit(main())
    except Exception as exc:
        if receipt_still_owned():
            try:js(RECEIPT/"failure.json",{"status":"HOLD","reason":type(exc).__name__+":"+str(exc)})
            except Exception:pass
        raise
