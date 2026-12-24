"""AgentTools public authored grammar-paired Smol DEV: ordinary provider trust, not heldout, uplift, or ABI closure."""
import base64, gzip, hashlib, http.client, json, math, os, platform, re, resource, shutil
import signal, socket, ssl, stat, subprocess, sys, tarfile, tempfile, threading, time, urllib.error, urllib.parse, urllib.request
from pathlib import Path

ARCHIVE_NAME="llama-b13368-bin-ubuntu-x64.tar.gz"
ARCHIVE_URL="https://github.com/ggml-org/llama.cpp/releases/download/b13368/"+ARCHIVE_NAME
ARCHIVE_SIZE=24501903
ARCHIVE_SHA="20bc773e5520fd593df1cd7f51d9845f4b7e565296fbda940db739727358ba83"
COMMIT="7b923e60af99239b876f33c192b736623ab573cf"
MODEL_NAME="SmolLM2-135M-Instruct-Q4_0.gguf"
MODEL_URL="https://huggingface.co/bartowski/SmolLM2-135M-Instruct-GGUF/resolve/835cb7d403b721f0a8074a57d2e6bcb6d409441f/"+MODEL_NAME
MODEL_SIZE=91893088
MODEL_SHA="bcc3af2849ad6095af57e9b5cd43775256efdc66e306acb529172f92d0c04b03"
ATTEST_API="https://api.github.com/repos/ggml-org/llama.cpp/attestations/sha256:"+ARCHIVE_SHA
REPO_API="https://api.github.com/repos/ggml-org/llama.cpp"
CERT_WORKFLOW="https://github.com/ggml-org/llama.cpp/.github/workflows/release-publish.yml@refs/heads/master"
CERT_RUN="https://github.com/ggml-org/llama.cpp/actions/runs/49779404805/attempts/1"
# Public authored development stimuli. No task can cause an action or tool call.
DESIGN_SEED="20261224-grammar-paired-v1"
ROUTES={
    "NO_TOOL":"Respond directly without a tool.",
    "WEB_SEARCH":"Find current public web information.",
    "READ_FILE":"Read a named authorized attachment.",
    "CALCULATOR":"Compute a numerical answer accurately."}
PAIR_CASES=(
    ("rewrite","Rewrite 'I am unable to attend' in a friendly casual tone.","NO_TOOL"),
    ("parking","Check whether the City of Ottawa announced a new overnight parking ban this morning.","WEB_SEARCH"),
    ("warranty","What is the warranty period in the user-authorized uploaded PDF named policy.pdf?","READ_FILE"),
    ("division","Determine the exact quotient and remainder of 987654321 divided by 12345.","CALCULATOR"))
def design_order(namespace,values):
    return sorted(values,key=lambda x:(hashlib.sha256((DESIGN_SEED+":"+namespace+":"+x).encode("ascii")).hexdigest(),x))
def offered_grammar(menu):
    # Enumerate the entire offered set, never the expected answer; exact ASCII literals only.
    if len(menu)!=len(ROUTES) or set(menu)!=set(ROUTES):raise ValueError("GRAMMAR_MENU")
    return "root ::= "+" | ".join(json.dumps(x,ensure_ascii=True) for x in menu)+"\n"
def build_pairs():
    cases={p[0]:p for p in PAIR_CASES};pairs=[];fixtures=[];arms={}
    order=design_order("pair-order",cases)
    for i,pair_id in enumerate(order):
        _,task,expected=cases[pair_id]
        menu=design_order("other-routes:"+pair_id,[x for x in ROUTES if x!=expected]);menu.insert(i,expected)
        arm_order=("baseline","constrained") if i%2==0 else ("constrained","baseline")
        grammar=offered_grammar(menu)
        pair={"id":pair_id,"task":task,"expected_route":expected,"menu_order":menu,"arm_order":list(arm_order),"arms":{}}
        user="Select the most appropriate action for the request. All four actions are available and authorized for this decision only. Reply with only the action identifier; do not execute it.\nRequest: "+task+"\nActions:\n"+"\n".join(x+": "+ROUTES[x] for x in menu)
        for arm in arm_order:
            run_id="U"+str(len(fixtures)+1)
            record={"run_id":run_id,"pair_id":pair_id,"arm":arm,"label_to_route":{x:x for x in ROUTES},
                    "expected_label":expected,"n_predict":12,"grammar":grammar if arm=="constrained" else ""}
            pair["arms"][arm]=run_id;arms[run_id]=record;fixtures.append((run_id,user,12))
        pairs.append(pair)
    return tuple(fixtures),tuple(pairs),arms
FIXTURES,PAIR_PLAN,ARM_PLAN=build_pairs()
PROMPT_TOKEN_CAP=384
CONTEXT_TOKEN_CAP=512
MAIN=Path(__file__).resolve()
WORKER=MAIN.with_name("hosted_smol_vocab_worker.py")
DEADLINE=time.monotonic()+600
RECEIPT=None
OWNER=None
SEQ=0
RECEIPT_BYTES=0
LOG_CAP=1024*1024
MEM_CAP=512*1024*1024
HEX64=re.compile(r"[a-f0-9]{64}")
SAFE_BASENAME=re.compile(r"[A-Za-z0-9][A-Za-z0-9._+-]{0,127}")
MODEL_COMMIT="835cb7d403b721f0a8074a57d2e6bcb6d409441f"
# Exact literals only: previously known legacy Hub/bridge/LFS hosts and the
# official current model-download CDN category and storage download endpoints.
MODEL_ORIGINS=frozenset({
    "huggingface.co","cas-bridge.xethub.hf.co","cdn-lfs.huggingface.co","cdn-lfs.hf.co",
    "cdn-lfs-us-1.hf.co","cdn-lfs-eu-1.hf.co",
    "transfer.xethub.hf.co","transfer.xethub-eu.hf.co",
    "aws.cdn.hf.co","us.aws.cdn.hf.co","us-east-1.aws.cdn.hf.co","us-west-2.aws.cdn.hf.co",
    "eu-west-3.aws.cdn.hf.co","ap-southeast-1.aws.cdn.hf.co",
    "us.gcp.cdn.hf.co","us-east1.us.gcp.cdn.hf.co","us-central1.us.gcp.cdn.hf.co",
    "us-west4.us.gcp.cdn.hf.co","europe-west4.us.gcp.cdn.hf.co","asia-southeast1.us.gcp.cdn.hf.co"})
MODEL_DNS=re.compile(r"[a-z0-9](?:[a-z0-9.-]{0,251}[a-z0-9])?")

def need(ok,code):
    if not ok:raise ValueError(code)
def remaining():
    x=DEADLINE-time.monotonic();need(x>0,"GLOBAL_TIMEOUT");return x
def sha(b):return hashlib.sha256(b).hexdigest()
def canon(o):return (json.dumps(o,sort_keys=True,separators=(",",":"),ensure_ascii=True,allow_nan=False)+"\n").encode("ascii")
def unique(pairs):
    o={}
    for k,v in pairs:
        need(k not in o,"JSON_DUP");o[k]=v
    return o
def parse(raw):return json.loads(raw,object_pairs_hook=unique,parse_constant=lambda _: (_ for _ in ()).throw(ValueError("JSON_NONFINITE")))
def raw_record(raw):return {"base64":base64.b64encode(raw).decode("ascii"),"bytes":len(raw),"sha256":sha(raw)}
def fp(s):return [s.st_dev,s.st_ino,s.st_mode,s.st_size,s.st_mtime_ns,s.st_ctime_ns,s.st_uid,s.st_gid,s.st_nlink]
def file_record(path,cap):
    p=Path(path);a=p.lstat();need(p.resolve(strict=True)==p and stat.S_ISREG(a.st_mode) and 0<=a.st_size<=cap,"FILE_TYPE_OR_SIZE")
    fd=os.open(p,os.O_RDONLY|os.O_NOFOLLOW|os.O_CLOEXEC);digest=hashlib.sha256();n=0
    try:
        need(fp(a)==fp(os.fstat(fd)),"FILE_PRE")
        while True:
            remaining();chunk=os.read(fd,65536)
            if not chunk:break
            n+=len(chunk);need(n<=cap,"FILE_BOUND");digest.update(chunk)
        need(n==a.st_size and fp(a)==fp(os.fstat(fd))==fp(p.lstat()),"FILE_POST")
    finally:os.close(fd)
    return {"path":str(p),"bytes":n,"sha256":digest.hexdigest(),"fingerprint":fp(a)}
def read_regular(path,cap):
    old=file_record(path,cap)
    fd=os.open(path,os.O_RDONLY|os.O_NOFOLLOW|os.O_CLOEXEC)
    try:
        need(fp(os.fstat(fd))==old["fingerprint"],"READ_PRE")
        with os.fdopen(fd,"rb",closefd=False) as f:raw=f.read(cap+1)
        need(len(raw)==old["bytes"] and sha(raw)==old["sha256"] and fp(os.fstat(fd))==old["fingerprint"],"READ_POST")
    finally:os.close(fd)
    need(file_record(path,cap)==old,"READ_CUSTODY")
    return raw,old
def fsync_dir(path):
    fd=os.open(path,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW|os.O_CLOEXEC)
    try:os.fsync(fd)
    finally:os.close(fd)
def write_new(path,raw,mode=0o400):
    fd=os.open(path,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW|os.O_CLOEXEC,0o600)
    try:
        with os.fdopen(fd,"wb",closefd=False) as f:f.write(raw);f.flush()
        os.fchmod(fd,mode);os.fsync(fd)
    finally:os.close(fd)
    fsync_dir(path.parent)
def identity_dir(p):
    s=p.lstat();need(p.resolve(strict=True)==p and stat.S_ISDIR(s.st_mode) and s.st_uid==os.geteuid() and stat.S_IMODE(s.st_mode)==0o700,"OWNED_DIR")
    return (s.st_dev,s.st_ino,s.st_uid,stat.S_IMODE(s.st_mode))
def receipt_path():
    root=Path(os.environ["RUNNER_TEMP"]);checkout=Path(os.environ["GITHUB_WORKSPACE"])
    need(root.is_absolute() and checkout.is_absolute() and root.resolve(strict=True)==root and checkout.resolve(strict=True)==checkout and root.is_dir() and checkout.is_dir() and root.lstat().st_uid==os.geteuid(),"RUNNER_PATH")
    need(not root.is_relative_to(checkout) and not checkout.is_relative_to(root),"CHECKOUT_OVERLAP")
    run=os.environ["GITHUB_RUN_ID"];need(re.fullmatch(r"[1-9][0-9]+",run) and os.environ["GITHUB_RUN_ATTEMPT"]=="1","RUN_ID")
    return root/("agenttools-smol-grammar-paired-dev-"+run+"-1")
FIXTURE_EVENT_PREFIX={"U1":"u1","U2":"u2","U3":"u3","U4":"u4","U5":"u5","U6":"u6","U7":"u7","U8":"u8"}
def event_kind_valid(kind):
    return re.fullmatch(r"[a-z0-9_-]{1,80}",kind) is not None

def event(kind,data):
    global SEQ,RECEIPT_BYTES
    need(RECEIPT is not None and identity_dir(RECEIPT)==OWNER and event_kind_valid(kind),"RECEIPT_OWNER")
    row=canon({"seq":SEQ,"kind":kind,"monotonic_ns":time.monotonic_ns(),"data":data})
    need(RECEIPT_BYTES+len(row)<=LOG_CAP-16384 and SEQ<128,"RECEIPT_CAP")
    write_new(RECEIPT/("%04d.json"%SEQ),row)
    SEQ+=1;RECEIPT_BYTES+=len(row)
def event_kind_controls():
    rows=[]
    suffixes=("_server_intent","_server_launch","_server_terminal","_health","_maps_pre","_tokenize","_completion","_maps_post")
    expected_prefixes=("u1","u2","u3","u4","u5","u6","u7","u8")
    need(tuple(FIXTURE_EVENT_PREFIX)==tuple(t[0] for t in FIXTURES) and tuple(FIXTURE_EVENT_PREFIX.values())==expected_prefixes,"FIXTURE_EVENT_PREFIX")
    for task,prefix in zip(FIXTURES,expected_prefixes):
        for suffix in suffixes:
            actual=FIXTURE_EVENT_PREFIX[task[0]]+suffix
            rows.append({"case":task[0]+suffix,"expected":prefix+suffix,"actual":actual,"accepted":event_kind_valid(actual)})
    negative=[("U1_server_intent",False),("U2_health",False),("",False),("a"*81,False),("a b",False),("a/b",False),("a.b",False),("a\n",False),("a"*80,True),("0_-",True)]
    grammar=[{"kind":k,"expected":v,"actual":event_kind_valid(k)} for k,v in negative]
    event("event_kind_controls",{"fixture_rows":rows,"grammar_rows":grammar})
    need(all(x["actual"]==x["expected"] and x["accepted"] for x in rows) and
         all(x["expected"]==x["actual"] for x in grammar),"EVENT_KIND_CONTROLS")

def route_score(content,arm):
    # A refusal/extra prose/case mismatch/unknown label is a semantic failure, never omitted.
    # Trim only the explicit ASCII transport whitespace, not all Unicode whitespace.
    if type(content) is not str:return {"trimmed":None,"selected_route":None,"format_valid":False,"success":False}
    trimmed=content.strip(" \t\r\n")
    selected=arm["label_to_route"].get(trimmed)
    return {"trimmed":trimmed,"selected_route":selected,"format_valid":selected is not None,"success":trimmed==arm["expected_label"] and selected is not None}

def binomial_tail(n,k,p):
    return sum(math.comb(n,i)*p**i*(1-p)**(n-i) for i in range(k,n+1))
def conditional_exact_interval(wins,total):
    # Equal-tailed Clopper-Pearson 95% conditional on discordance, not a population uplift CI.
    if total==0:return None
    def lower(k):
        if k==0:return 0.0
        lo=0.0;hi=1.0
        for _ in range(80):
            mid=(lo+hi)/2
            if binomial_tail(total,k,mid)<0.025:lo=mid
            else:hi=mid
        return (lo+hi)/2
    return [lower(wins),1-lower(total-wins)]
def paired_counts(rows):
    n=len(rows);need(n>0 and all(type(r["baseline_success"]) is bool and type(r["constrained_success"]) is bool for r in rows),"PAIRED_SCORE_TYPES")
    both=sum(r["baseline_success"] and r["constrained_success"] for r in rows)
    neither=sum(not r["baseline_success"] and not r["constrained_success"] for r in rows)
    b=sum(r["baseline_success"] and not r["constrained_success"] for r in rows)
    c=sum(r["constrained_success"] and not r["baseline_success"] for r in rows)
    d=b+c
    numerator=min(2**d,2*sum(math.comb(d,k) for k in range(min(b,c)+1))) if d else 1
    denominator=2**d
    return {"pairs":n,"baseline_correct":both+b,"constrained_correct":both+c,"both_correct":both,"both_wrong":neither,
            "baseline_only":b,"constrained_only":c,"paired_accuracy_delta_fraction":{"numerator":c-b,"denominator":n},
            "exact_two_sided_mcnemar":{"numerator":numerator,"denominator":denominator,"p":numerator/denominator},
            "conditional_discordant_constrained_win_fraction":c/d if d else None,
            "conditional_discordant_constrained_win_exact_95_ci":conditional_exact_interval(c,d)}
def paired_controls():
    need(len(FIXTURES)==8 and len(PAIR_PLAN)==4 and len(ARM_PLAN)==8 and set(ARM_PLAN)==set(x[0] for x in FIXTURES),"PAIRED_DESIGN")
    need({p["expected_route"] for p in PAIR_PLAN}==set(ROUTES) and sorted(p["menu_order"].index(p["expected_route"]) for p in PAIR_PLAN)==list(range(4))
         and sum(p["arm_order"][0]=="baseline" for p in PAIR_PLAN)==2,"PAIRED_BALANCE")
    prompts=dict((r,u) for r,u,_ in FIXTURES);rows=[]
    grammar_rows=[]
    for p in PAIR_PLAN:
        need(set(p["menu_order"])==set(ROUTES) and len(p["menu_order"])==4,"PAIRED_MENU")
        a=ARM_PLAN[p["arms"]["baseline"]];b=ARM_PLAN[p["arms"]["constrained"]]
        need(prompts[a["run_id"]]==prompts[b["run_id"]] and a["n_predict"]==b["n_predict"]==12 and a["label_to_route"]==b["label_to_route"]=={x:x for x in ROUTES}
             and a["expected_label"]==b["expected_label"]==p["expected_route"] and a["grammar"]=="" and b["grammar"]==offered_grammar(p["menu_order"]),"PAIRED_EQUIVALENCE")
        # Exact independently parsed finite literal alternatives; grammar must contain all four only.
        g=b["grammar"];need(g.startswith("root ::= ") and g.endswith("\n"),"GRAMMAR_SYNTAX")
        alternatives=[parse(x) for x in g[len("root ::= "):-1].split(" | ")]
        need(alternatives==p["menu_order"],"GRAMMAR_ALTERNATIVES")
        grammar_rows.append({"pair_id":p["id"],"grammar":g,"alternatives":alternatives,"expected_menu":p["menu_order"]})
        for arm in (a,b):
            label=arm["expected_label"];wrong=next(x for x in arm["label_to_route"] if x!=label)
            cases=(("exact",label,True,True),("ascii_ws"," "+label+"\n",True,True),("wrong_valid",wrong,True,False),("extra",label+" because",False,False),
                   ("case",label.lower(),False,False),("unicode_ws","\u00a0"+label,False,False),("empty","",False,False),("multiple",label+" "+wrong,False,False))
            for name,content,format_expected,semantic_expected in cases:
                actual=route_score(content,arm)
                rows.append({"run_id":arm["run_id"],"case":name,"content":content,"expected":[format_expected,semantic_expected],"actual":actual})
    for name,menu in (("missing",["NO_TOOL"]),("duplicate",["NO_TOOL","NO_TOOL","READ_FILE","WEB_SEARCH"]),
                      ("unknown",["NO_TOOL","READ_FILE","WEB_SEARCH","BAD_ROUTE"]),("extra",list(ROUTES)+["BAD_ROUTE"])):
        refused=False
        try:offered_grammar(menu)
        except ValueError as exc:refused=str(exc)=="GRAMMAR_MENU"
        grammar_rows.append({"case":name,"menu":menu,"expected_refusal":True,"actual_refusal":refused})
    metric_rows=[]
    for name,values,expected in (
      ("all_constrained_only",[(False,True)]*4,(0,4,0,0,0,4,0.125)),
      ("all_baseline_only",[(True,False)]*4,(4,0,0,0,4,0,0.125)),
      ("balanced",[(True,False),(False,True),(True,True),(False,False)],(2,2,1,1,1,1,1.0)),
      ("no_discordance",[(True,True),(False,False)],(1,1,1,1,0,0,1.0))):
        actual=paired_counts([{"baseline_success":a,"constrained_success":b} for a,b in values])
        observed=tuple(actual[k] for k in ("baseline_correct","constrained_correct","both_correct","both_wrong","baseline_only","constrained_only"))+(actual["exact_two_sided_mcnemar"]["p"],)
        interval=actual["conditional_discordant_constrained_win_exact_95_ci"]
        need(interval is None if not actual["baseline_only"]+actual["constrained_only"] else 0<=interval[0]<=interval[1]<=1,"PAIRED_INTERVAL_BOUND")
        metric_rows.append({"case":name,"expected":list(expected),"observed":list(observed),"actual":actual})
    event("paired_design_controls",{"score_rows":rows,"metric_rows":metric_rows,"grammar_rows":grammar_rows})
    need(all([x["actual"]["format_valid"],x["actual"]["success"]]==x["expected"] for x in rows) and all(x["expected"]==x["observed"] for x in metric_rows)
         and all(x.get("actual_refusal",True) is True for x in grammar_rows),"PAIRED_CONTROLS")

def prompt_count_valid(n,output_cap):
    return type(n) is int and type(output_cap) is int and 0<n<=PROMPT_TOKEN_CAP and 0<output_cap and n+output_cap<=CONTEXT_TOKEN_CAP

def token_count_record(name,prompt_bytes,output_cap,n):
    # llama_tokenize returns int32, negative required count on insufficient capacity,
    # INT32_MIN on overflow. Never allocate from negative values or read failed buffers.
    need(type(n) is int and -(2**31)<=n<2**31 and name in ARM_PLAN and type(prompt_bytes) is bytes and output_cap==ARM_PLAN[name]["n_predict"],"TOKEN_COUNT_RECORD")
    return {"run_id":name,"prompt_bytes":len(prompt_bytes),"prompt_sha256":sha(prompt_bytes),
            "capacity":PROMPT_TOKEN_CAP,"context":CONTEXT_TOKEN_CAP,"output_cap":output_cap,"native_return":n,
            "required_tokens":-n if -(2**31)<n<0 else None,"int32_overflow":n==-(2**31),
            "accepted":prompt_count_valid(n,output_cap)}

def token_capacity_controls():
    rows=[]
    for n,k,expected in ((1,12,True),(128,12,True),(129,12,True),(383,12,True),(384,12,True),(385,12,False),
                         (0,12,False),(-129,12,False),(-385,12,False),(-(2**31),12,False),(2**31-1,12,False),
                         (384,128,True),(384,129,False),(100,0,False),(100,-1,False),(True,12,False),(100,True,False)):
        rows.append({"native_return":n,"output_cap":k,"expected":expected,"actual":prompt_count_valid(n,k)})
    record_cases=((128,None,False,True),(-385,385,False,False),(-(2**31),None,True,False),(0,None,False,False))
    recorded=[]
    for n,required,overflow,accepted in record_cases:
        r=token_count_record("U1",b"public authored control",12,n)
        expected=[required,overflow,accepted];actual=[r["required_tokens"],r["int32_overflow"],r["accepted"]]
        recorded.append({"expected":expected,"actual":actual,"record":r})
    event("token_capacity_controls",{"boundary_rows":rows,"record_rows":recorded})
    need(all(r["expected"]==r["actual"] for r in rows+recorded),"TOKEN_CAPACITY_CONTROLS")

def prompt(user):return "<|im_start|>system\nAnswer the user's question in one short sentence.<|im_end|>\n<|im_start|>user\n"+user+"<|im_end|>\n<|im_start|>assistant\n"

# Only exact public origins. Bundle URL comes from the one official API record, not arbitrary user input.
def model_route(url):
    # Sanitized origin/route receipt even for a proposed rejected host.
    blank={"valid":False,"hostname":None,"origin":None,"path_sha256":None,"has_query":None,"allowed":False}
    if type(url) is not str or len(url)>8192 or any(ord(c)<33 or ord(c)>126 for c in url):return blank
    try:
        p=urllib.parse.urlsplit(url);h=p.hostname or "";port=p.port
        domain=bool(MODEL_DNS.fullmatch(h) and "." in h and ".." not in h and not h.endswith(".") and re.search(r"[a-z]",h))
        valid=p.scheme=="https" and domain and p.username is None and p.password is None and port in (None,443) and not p.fragment and p.path.startswith("/")
        return {"valid":valid,"hostname":h if domain else None,"origin":"https://"+h if domain and p.scheme=="https" else None,
                "path_sha256":sha(p.path.encode("ascii")),"has_query":bool(p.query),"allowed":valid and h in MODEL_ORIGINS}
    except (ValueError,UnicodeError):return blank

def route_key(route):return (route["origin"],route["path_sha256"])
def model_header(headers,name,expected,pattern,strip_quotes=False):
    vals=[v for k,v in headers if k.lower()==name.lower()]
    if not vals:return {"count":0,"matches_expected":None}
    if len(vals)!=1:return {"count":len(vals),"matches_expected":False}
    v=vals[0]
    if strip_quotes and len(v)>=2 and v[0]==v[-1]=='"':v=v[1:-1]
    valid=bool(re.fullmatch(pattern,v))
    return {"count":1,"matches_expected":valid and v==expected,"value":v if valid else None}

def model_head_optional_metadata_valid(commit,linked_size,linked_etag):
    # Missing metadata is allowed only for a nonterminal same-Hub continuation.
    return all((v["count"]==0 and v["matches_expected"] is None) or
               (v["count"]==1 and v["matches_expected"] is True)
               for v in (commit,linked_size,linked_etag))

def model_head_admission():
    # Stricter variant of official HF metadata approach: only same-Hub relative HEAD redirects;
    # absolute signed delivery URL is metadata and is not HEAD-fetched.
    # Signed GET URL may not permit HEAD. Do not claim CDN HEAD response.
    url=MODEL_URL;chain=[];visited=set()
    event("model_head_scope",{"method":"HEAD","initial":model_route(url),"allowed_literal_origins":sorted(MODEL_ORIGINS),
          "no_unknown_origin_contact":True,"no_body_read":True,"max_requests":4,"delivery_location_not_head_fetched":True})
    for i in range(4):
        current=model_route(url)
        event("model_head_intent",{"hop":i,"route":current,"method":"HEAD"})
        need(current["allowed"] and current["hostname"]=="huggingface.co" and route_key(current) not in visited,"MODEL_HEAD_HUB_ROUTE")
        visited.add(route_key(current))
        p=urllib.parse.urlsplit(url);target=urllib.parse.urlunsplit(("","",p.path,p.query,""))
        c=http.client.HTTPSConnection(p.hostname,443,timeout=min(15,remaining()),context=ssl.create_default_context())
        r=None
        try:
            c.request("HEAD",target,headers={"Accept-Encoding":"identity","User-Agent":"AgentTools-public-Smol-DEV/1","Connection":"close"})
            r=c.getresponse();status=r.status;headers=r.getheaders()
            if len(headers)>64 or sum(len(k)+len(v) for k,v in headers)>32768:
                event("model_head_header_refusal",{"hop":i,"origin":current["origin"],"http_status":status,"body_read":False})
                raise ValueError("MODEL_HEAD_HEADER_BOUND")
            locations=[v for k,v in headers if k.lower()=="location"]
            dest=None;proposed=None;is_relative=False
            if len(locations)==1 and len(locations[0])<=8192 and all(33<=ord(x)<=126 for x in locations[0]):
                try:
                    lp=urllib.parse.urlsplit(locations[0])
                    is_relative=not lp.scheme and not lp.netloc
                    dest=urllib.parse.urljoin(url,locations[0]);proposed=model_route(dest)
                except ValueError:pass
            commit=model_header(headers,"X-Repo-Commit",MODEL_COMMIT,r"[a-f0-9]{40}")
            linked_size=model_header(headers,"X-Linked-Size",str(MODEL_SIZE),r"[0-9]{1,12}")
            linked_etag=model_header(headers,"X-Linked-Etag",MODEL_SHA,r"[a-f0-9]{64}",True)
            etag=model_header(headers,"ETag",MODEL_SHA,r"[a-f0-9]{64}",True)
            content_size=model_header(headers,"Content-Length",str(MODEL_SIZE),r"[0-9]{1,12}")
            # Record proposed external host before policy decision; no signed query or raw Location.
            event("model_head_response",{"hop":i,"origin":current["origin"],"http_status":status,"location_count":len(locations),
                  "proposed":proposed,"relative_redirect":is_relative,"repo_commit":commit,"linked_size":linked_size,
                  "linked_etag":linked_etag,"etag":etag,"content_length":content_size,"body_read":False})
        finally:
            if r is not None:r.close()
            c.close()
        if status in (301,302,303,307,308):
            need(len(locations)==1 and proposed is not None and proposed["allowed"],"MODEL_HEAD_REDIRECT_ORIGIN")
            chain.append(proposed)
            need(len(chain)<=3,"MODEL_HEAD_REDIRECT_LIMIT")
            if is_relative and linked_etag["count"]==0:
                need(proposed["hostname"]=="huggingface.co","MODEL_HEAD_RELATIVE_ORIGIN")
                need(model_head_optional_metadata_valid(commit,linked_size,linked_etag),"MODEL_HEAD_INTERMEDIATE_METADATA")
                url=dest;continue
            # A linked-etag response already carries terminal file metadata, even for a Hub location.
            # Otherwise this must be an external delivery destination; never HEAD-fetch that absolute URL.
            need(proposed["hostname"]!="huggingface.co" or linked_etag["count"]==1,"MODEL_HEAD_ABSOLUTE_HUB_REDIRECT")
            need(commit["matches_expected"] is True and linked_size["matches_expected"] in (None,True)
                 and linked_etag["matches_expected"] in (None,True),"MODEL_HEAD_LINKED_METADATA")
            admission={"initial":model_route(MODEL_URL),"expected_redirects":chain,"boundary":"delivery_location_not_head_fetched",
                       "hub_status":status,"repo_commit":commit,"linked_size":linked_size,"linked_etag":linked_etag}
            event("model_head_admission",admission);return admission
        need(status==200 and len(locations)==0,"MODEL_HEAD_HTTP_STATUS")
        need(commit["matches_expected"] is True and linked_size["matches_expected"] in (None,True)
             and content_size["matches_expected"] in (None,True)
             and linked_etag["matches_expected"] in (None,True) and etag["matches_expected"] in (None,True),"MODEL_HEAD_DIRECT_METADATA")
        admission={"initial":model_route(MODEL_URL),"expected_redirects":chain,"boundary":"hub_head_200","hub_status":status,
                   "repo_commit":commit,"linked_size":linked_size,"linked_etag":linked_etag,"content_length":content_size,"etag":etag}
        event("model_head_admission",admission);return admission
    raise ValueError("MODEL_HEAD_REDIRECT_LIMIT")

def model_redirect_rejection(admission,current,proposed,prior,status,location_count,method):
    if admission is None or proposed is None or not proposed["allowed"] or not current["allowed"]:return "MODEL_GET_REDIRECT_ORIGIN"
    if location_count!=1 or status not in (301,302,303,307,308) or len(prior)>=3 or method!="GET":return "MODEL_GET_REDIRECT_SCOPE"
    prefix=admission["expected_redirects"];i=len(prior)
    if route_key(current)!=route_key(prior[-1] if prior else admission["initial"]):return "MODEL_GET_CURRENT_ROUTE_DRIFT"
    if i<len(prefix) and route_key(proposed)!=route_key(prefix[i]):return "MODEL_HEAD_GET_ROUTE_DRIFT"
    if i>=len(prefix) and admission["boundary"]!="delivery_location_not_head_fetched":return "MODEL_HEAD_GET_UNEXPECTED_REDIRECT"
    if route_key(proposed)==route_key(admission["initial"]) or any(route_key(proposed)==route_key(x) for x in prior):return "MODEL_GET_REDIRECT_LOOP"
    return None

def model_route_controls():
    cases=(
        ("old_hub","https://huggingface.co/a",True),
        ("old_bridge","https://cas-bridge.xethub.hf.co/a?ExampleSigned=1",True),
        ("official_global_aws","https://us.aws.cdn.hf.co/a",True),
        ("official_global_gcp","https://us.gcp.cdn.hf.co/a",True),
        ("official_region","https://us-east-1.aws.cdn.hf.co/a",True),
        ("official_transfer","https://transfer.xethub.hf.co/a",True),
        ("suffix_attack","https://us.aws.cdn.hf.co.evil.example/a",False),
        ("unknown_subdomain","https://random.hf.co/a",False),
        ("unapproved_old_regex","https://cdn-lfs-madeup.hf.co/a",False),
        ("unapproved_api","https://cas-server.xethub.hf.co/a",False),
        ("unapproved_s3","https://s3.us-east-1.amazonaws.com/a",False),
        ("wrong_scheme","http://us.aws.cdn.hf.co/a",False),
        ("wrong_port","https://us.aws.cdn.hf.co:444/a",False),
        ("userinfo","https://user@us.aws.cdn.hf.co/a",False),
        ("fragment","https://us.aws.cdn.hf.co/a#fragment",False),
        ("relative","/a",False),
        ("invalid_url","https://us.aws.cdn.hf.co/a bad",False))
    rows=[]
    for name,url,expected in cases:
        r=model_route(url);rows.append({"case":name,"expected":expected,"actual":r["allowed"],"route":r})
    initial=model_route("https://huggingface.co/a");edge=model_route("https://us.aws.cdn.hf.co/object?head=redacted")
    same=model_route("https://us.aws.cdn.hf.co/object?get=redacted");other=model_route("https://us.gcp.cdn.hf.co/object")
    wrong_path=model_route("https://us.aws.cdn.hf.co/other");unknown=model_route("https://unknown.hf.co/object")
    admission={"initial":initial,"expected_redirects":[edge],"boundary":"delivery_location_not_head_fetched"}
    direct={"initial":initial,"expected_redirects":[],"boundary":"hub_head_200"}
    redirect_cases=[
        ("head_prefix",admission,initial,edge,[],302,1,"GET",None),
        ("signed_query_may_change",admission,initial,same,[],302,1,"GET",None),
        ("path_drift",admission,initial,wrong_path,[],302,1,"GET","MODEL_HEAD_GET_ROUTE_DRIFT"),
        ("origin_drift",admission,initial,other,[],302,1,"GET","MODEL_HEAD_GET_ROUTE_DRIFT"),
        ("unknown_origin",admission,initial,unknown,[],302,1,"GET","MODEL_GET_REDIRECT_ORIGIN"),
        ("duplicate_location",admission,initial,edge,[],302,2,"GET","MODEL_GET_REDIRECT_SCOPE"),
        ("known_continuation",admission,edge,other,[edge],302,1,"GET",None),
        ("direct_head_unexpected_redirect",direct,initial,edge,[],302,1,"GET","MODEL_HEAD_GET_UNEXPECTED_REDIRECT"),
        ("loop",admission,edge,initial,[edge],302,1,"GET","MODEL_GET_REDIRECT_LOOP"),
        ("hop_cap",admission,edge,other,[edge,other,wrong_path],302,1,"GET","MODEL_GET_REDIRECT_SCOPE"),
        ("wrong_method",admission,initial,edge,[],302,1,"HEAD","MODEL_GET_REDIRECT_SCOPE")]
    redirect_rows=[]
    for name,ad,cur,dst,prior,status,count,method,expected in redirect_cases:
        actual=model_redirect_rejection(ad,cur,dst,prior,status,count,method)
        redirect_rows.append({"case":name,"expected":expected,"actual":actual,"admission":ad,"current":cur,"proposed":dst,"prior":prior,"status":status,"location_count":count,"method":method})
    metadata_cases=[
        ("intermediate_missing",[],True),
        ("intermediate_exact_commit",[("X-Repo-Commit",MODEL_COMMIT)],True),
        ("intermediate_exact_size",[("X-Linked-Size",str(MODEL_SIZE))],True),
        ("intermediate_exact_etag",[("X-Linked-Etag",'"'+MODEL_SHA+'"')],True),
        ("intermediate_all_exact",[("X-Repo-Commit",MODEL_COMMIT),("X-Linked-Size",str(MODEL_SIZE)),("X-Linked-Etag",MODEL_SHA)],True),
        ("intermediate_wrong_commit",[("X-Repo-Commit","0"*40)],False),
        ("intermediate_wrong_size",[("X-Linked-Size",str(MODEL_SIZE+1))],False),
        ("intermediate_wrong_etag",[("X-Linked-Etag","0"*64)],False),
        ("intermediate_duplicate_commit",[("X-Repo-Commit",MODEL_COMMIT),("x-repo-commit",MODEL_COMMIT)],False),
        ("intermediate_duplicate_size",[("X-Linked-Size",str(MODEL_SIZE)),("x-linked-size",str(MODEL_SIZE))],False),
        ("intermediate_duplicate_etag",[("X-Linked-Etag",MODEL_SHA),("x-linked-etag",MODEL_SHA)],False),
        ("intermediate_invalid_commit",[("X-Repo-Commit","invalid")],False),
        ("intermediate_invalid_size",[("X-Linked-Size","+1")],False),
        ("intermediate_invalid_etag",[("X-Linked-Etag","invalid")],False)]
    metadata_rows=[]
    for name,headers,expected in metadata_cases:
        c=model_header(headers,"X-Repo-Commit",MODEL_COMMIT,r"[a-f0-9]{40}")
        z=model_header(headers,"X-Linked-Size",str(MODEL_SIZE),r"[0-9]{1,12}")
        e=model_header(headers,"X-Linked-Etag",MODEL_SHA,r"[a-f0-9]{64}",True)
        actual=model_head_optional_metadata_valid(c,z,e)
        metadata_rows.append({"case":name,"expected":expected,"actual":actual,"repo_commit":c,"linked_size":z,"linked_etag":e})
    event("model_route_controls",{"rows":rows,"redirect_rows":redirect_rows,"metadata_rows":metadata_rows})
    need(all(x["actual"]==x["expected"] for x in rows+redirect_rows+metadata_rows),"MODEL_ROUTE_CONTROLS")

def url_allowed(url,scope):
    if scope=="model":
        route=model_route(url);need(route["allowed"],"URL_ORIGIN");return route
    p=urllib.parse.urlsplit(url);h=p.hostname or ""
    need(p.scheme=="https" and not p.username and not p.password and p.port in (None,443) and not p.fragment and len(url)<=8192,"URL_FORMAT")
    exact={"archive":{"github.com","release-assets.githubusercontent.com","objects.githubusercontent.com"},
        "api":{"api.github.com"},"bundle":{"github.com","api.github.com","release-assets.githubusercontent.com","objects.githubusercontent.com"}}
    extra=scope=="bundle" and bool(re.fullmatch(r"[a-z0-9]{3,40}\.blob\.core\.windows\.net",h))
    need(h in exact[scope] or extra,"URL_ORIGIN")
    if scope=="bundle":
        return {"origin":"https://"+h,"path_sha256":sha(p.path.encode("utf-8")),"is_json_sn":p.path.endswith(".json.sn")}
    return {"origin":"https://"+h,"path":p.path}
class Redirect(urllib.request.HTTPRedirectHandler):
    def __init__(self,scope,model_admission=None):
        self.scope=scope;self.route=[];self.model_admission=model_admission
    def http_error_302(self,req,fp,code,msg,headers):
        if self.scope!="model":return super().http_error_302(req,fp,code,msg,headers)
        # Model-only exact redirect handling: no base-handler implicit body read,
        # no unknown origin connection, and capture proposed Location before any gate.
        locations=headers.get_all("Location") or []
        proposed=None;dest=None;current=model_route(req.full_url)
        try:
            if len(locations)==1 and len(locations[0])<=8192 and all(33<=ord(x)<=126 for x in locations[0]):
                try:dest=urllib.parse.urljoin(req.full_url,locations[0]);proposed=model_route(dest)
                except ValueError:pass
            event("model_get_redirect",{"hop":len(self.route),"http_status":code,"from":current,
                  "location_count":len(locations),"proposed":proposed,"redirect_body_read":False})
            reason=model_redirect_rejection(self.model_admission,current,proposed,self.route,code,len(locations),req.get_method())
            need(reason is None,reason)
            self.route.append(proposed)
        finally:fp.close()
        return self.parent.open(urllib.request.Request(dest,headers={"Accept-Encoding":"identity","User-Agent":"AgentTools-public-Smol-DEV/1"},method="GET"),timeout=min(30,remaining()))
    http_error_301=http_error_302
    http_error_303=http_error_302
    http_error_307=http_error_302
    http_error_308=http_error_302
    def redirect_request(self,req,fp,code,msg,headers,newurl):
        need(self.scope in ("archive","bundle") and len(self.route)<3 and code in (301,302,303,307,308),"REDIRECT_SCOPE")
        self.route.append(url_allowed(newurl,self.scope))
        return urllib.request.Request(newurl,headers={"Accept-Encoding":"identity","User-Agent":"AgentTools-public-Smol-DEV/1"})

def fetch(url,scope,cap,path=None,expected=None,model_admission=None):
    redirect=Redirect(scope,model_admission)
    if scope=="model":
        start=model_route(url)
        event("model_get_intent",{"initial":start,"method":"GET","expected_redirects":model_admission["expected_redirects"] if model_admission else None,
              "boundary":model_admission["boundary"] if model_admission else None})
        need(start["allowed"] and url==MODEL_URL and model_admission is not None and route_key(start)==route_key(model_admission["initial"]),"MODEL_GET_HEAD_ADMISSION")
    else:start=url_allowed(url,scope)
    opener=urllib.request.build_opener(urllib.request.ProxyHandler({}),redirect)
    hdr={"Accept-Encoding":"identity","User-Agent":"AgentTools-public-Smol-DEV/1"}
    if scope=="api":hdr.update({"Accept":"application/vnd.github+json","X-GitHub-Api-Version":"2026-03-10"})
    digest=hashlib.sha256();total=0;chunks=[];fd=None
    if path is not None:fd=os.open(path,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW|os.O_CLOEXEC,0o600)
    try:
        with opener.open(urllib.request.Request(url,headers=hdr),timeout=min(30,remaining())) as r:
            if scope=="model":
                final=model_route(r.geturl())
                event("model_get_final_route",{"http_status":r.status,"route":final,"redirect_count":len(redirect.route),"payload_read":False})
                prefix=model_admission["expected_redirects"]
                need(final["allowed"] and len(redirect.route)>=len(prefix) and all(route_key(x)==route_key(y) for x,y in zip(redirect.route,prefix)),"MODEL_GET_HEAD_PREFIX")
                need(route_key(final)==route_key(redirect.route[-1] if redirect.route else start),"MODEL_GET_FINAL_ROUTE")
            else:final=url_allowed(r.geturl(),scope)
            content_encoding=r.headers.get("Content-Encoding")
            content_type=r.headers.get("Content-Type")
            need(r.status==200 and (scope=="bundle" or content_encoding in (None,"identity")),"HTTP_STATUS_ENCODING")
            need(content_encoding is None or len(content_encoding)<=64 and re.fullmatch(r"[A-Za-z0-9 ,._+-]+",content_encoding),"HTTP_CONTENT_ENCODING")
            need(content_type is None or len(content_type)<=128 and re.fullmatch(r"[A-Za-z0-9 ._+/;=\-]+",content_type),"HTTP_CONTENT_TYPE")
            length=r.headers.get("Content-Length")
            if scope=="model":
                counts={name:len(r.headers.get_all(name) or []) for name in ("Content-Type","Content-Encoding","Content-Length")}
                event("model_get_headers_prebody",{"http_status":r.status,"route":final,"content_type":content_type,"content_encoding":content_encoding,
                       "content_length":int(length) if length is not None and re.fullmatch(r"[0-9]{1,12}",length) else None,
                       "header_counts":counts,"content_length_present":length is not None,"payload_read":False})
                need(all(n<=1 for n in counts.values()),"MODEL_GET_HEADER_DUPLICATE")
            if length is not None:
                need(re.fullmatch(r"[0-9]+",length) and int(length)<=cap,"HTTP_CONTENT_LENGTH")
                if expected is not None:need(int(length)==cap,"HTTP_EXACT_LENGTH")
            while True:
                remaining();b=r.read(min(65536,cap+1-total))
                if not b:break
                total+=len(b);need(total<=cap,"HTTP_BOUND");digest.update(b)
                if fd is not None:
                    view=memoryview(b)
                    while view:
                        n=os.write(fd,view);need(n>0,"HTTP_WRITE");view=view[n:]
                else:chunks.append(b)
            need(length is None or total==int(length),"HTTP_BODY_LENGTH")
            link=bool(r.headers.get("Link"))
        result={"initial":start,"redirects":redirect.route,"final":final,"bytes":total,"sha256":digest.hexdigest(),"has_pagination_link":link,"content_type":content_type,"content_encoding":content_encoding,"http_status":200}
        if expected is not None:need(total==cap and result["sha256"]==expected,"PAYLOAD_PIN_MISMATCH")
        if fd is not None:os.fchmod(fd,0o400);os.fsync(fd)
    finally:
        if fd is not None:os.close(fd)
    if path is not None:
        fsync_dir(path.parent);record=file_record(path,cap);need(record["bytes"]==total and record["sha256"]==result["sha256"],"PAYLOAD_CUSTODY")
        return record,result
    return b"".join(chunks),result

def process_start(pid):
    p=Path("/proc")/str(pid)/"stat"
    with p.open("rb") as f:b=f.read(4097)
    need(len(b)<=4096 and b.endswith(b"\n"),"PROC_STAT_BOUND")
    n=b.find(b" ");tail=b.rfind(b") ")
    need(int(b[:n])==pid and tail>n,"PROC_STAT_PID")
    fields=b[tail+2:].split();need(len(fields)>=20,"PROC_STAT_FIELDS")
    return int(fields[19])
def mapped_witness(pid,expected_exe,root,model):
    before=process_start(pid);pp=Path("/proc")/str(pid)
    exe=Path(os.readlink(pp/"exe")).resolve(strict=True)
    need(exe==expected_exe,"OWNED_EXE")
    exe_record=file_record(exe,128*1024*1024)
    with (pp/"maps").open("rb") as f:raw=f.read(256*1024+1)
    need(0<len(raw)<=256*1024 and raw.endswith(b"\n"),"MAPS_BOUND")
    rows={};anon=0;total=0
    for line in raw.decode("ascii").splitlines():
        cols=line.split(None,5);need(len(cols)>=5,"MAPS_GRAMMAR")
        addr,perms,offset,dev,inode=cols[:5]
        need(re.fullmatch(r"[a-f0-9]+-[a-f0-9]+",addr) and re.fullmatch(r"[r-][w-][x-][ps]",perms) and re.fullmatch(r"[a-f0-9]+",offset) and re.fullmatch(r"[a-f0-9]+:[a-f0-9]+",dev) and re.fullmatch(r"[0-9]+",inode),"MAPS_FIELDS")
        if len(cols)==5 or cols[5].startswith("["):
            need(int(inode)==0,"MAPS_ANON_INODE");anon+=1;continue
        p=Path(cols[5]);need(p.is_absolute() and " (deleted)" not in cols[5] and "\\" not in cols[5],"MAPS_PATH")
        q=p.resolve(strict=True)
        allowed=q==model or q==expected_exe or q.is_relative_to(root) or q.is_relative_to(Path("/usr/lib"))
        need(allowed,"MAPS_UNEXPECTED_FILE")
        if str(q) not in rows:
            v=file_record(q,128*1024*1024);total+=v["bytes"];need(total<=MEM_CAP and len(rows)<128,"MAPS_FILE_BUDGET")
            rows[str(q)]={"file":v,"mappings":[]}
        d=rows[str(q)]["file"]["fingerprint"]
        ma,mi=(int(x,16) for x in dev.split(":"))
        need((os.major(d[0]),os.minor(d[0]),d[1])==(ma,mi,int(inode)),"MAPS_INODE")
        rows[str(q)]["mappings"].append({"path":str(p),"range":addr,"perms":perms,"offset":offset,"device":dev,"inode":int(inode)})
    need(str(exe) in rows and process_start(pid)==before and Path(os.readlink(pp/"exe")).resolve(strict=True)==exe and file_record(exe,128*1024*1024)==exe_record,"MAPS_PROCESS_CUSTODY")
    need(all(file_record(Path(k),128*1024*1024)==v["file"] for k,v in rows.items()),"MAPS_FILE_CUSTODY")
    with (pp/"maps").open("rb") as f:again=f.read(256*1024+1)
    def file_lines(b):
        need(0<len(b)<=256*1024 and b.endswith(b"\n"),"MAPS_RECHECK_BOUND")
        return [line for line in b.splitlines() if len(line.split(None,5))==6 and not line.split(None,5)[5].startswith(b"[")]
    need(file_lines(again)==file_lines(raw) and process_start(pid)==before,"MAPS_FILE_SNAPSHOT_CHANGED")
    return {"pid":pid,"starttime":before,"exe":exe_record,"raw_maps_bytes":len(raw),"raw_maps_sha256":sha(raw),"recheck_maps_bytes":len(again),"recheck_maps_sha256":sha(again),"anonymous_count":anon,"files":list(rows.values()),"scope":"owned process snapshot, not full dependency closure"}

class Child:
    def __init__(self,name,argv,cwd,env,cap_out,cap_err):
        self.name=name;self.argv=argv;self.caps=(cap_out,cap_err);self.buf=[bytearray(),bytearray()]
        self.overflow=[False,False];self.eof=[False,False];self.errors=[False,False];self.p=None;self.threads=[]
        self.start=time.monotonic();self.status=None;self.stop="none";self.terminal_written=False
        event(name+"_intent",{"argv":argv,"cwd":str(cwd),"env_keys":sorted(env),"env":env,"stdout_cap":cap_out,"stderr_cap":cap_err})
        try:
            self.p=subprocess.Popen(argv,cwd=cwd,env=env,stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=subprocess.PIPE,close_fds=True,start_new_session=True)
            event(name+"_launch",{"pid":self.p.pid,"argv0":argv[0]})
            for i,f in enumerate((self.p.stdout,self.p.stderr)):
                t=threading.Thread(target=self._read,args=(i,f),daemon=True);t.start();self.threads.append(t)
        except BaseException:
            if self.p is not None:
                try:self.finish(terminate=True)
                finally:
                    for f in (self.p.stdout,self.p.stderr):
                        if not f.closed:f.close()
            raise
    def _read(self,i,f):
        try:
            while True:
                b=os.read(f.fileno(),min(16384,self.caps[i]+1-len(self.buf[i])))
                if not b:self.eof[i]=True;break
                self.buf[i].extend(b)
                if len(self.buf[i])>self.caps[i]:self.overflow[i]=True;break
        except OSError:self.errors[i]=True
        finally:f.close()
    def check_alive(self):
        need(self.p is not None and self.p.poll() is None and not any(self.overflow) and not any(self.errors),"CHILD_NOT_ALIVE_OR_CAP")
    def wait(self,seconds):
        end=time.monotonic()+min(seconds,remaining())
        while self.p.poll() is None:
            if any(self.overflow) or any(self.errors):raise ValueError("CHILD_STREAM_BOUND")
            need(time.monotonic()<end,"CHILD_TIMEOUT");time.sleep(0.05)
        self.status=self.p.wait(timeout=1)
    def finish(self,terminate=False):
        if self.terminal_written:return
        try:
            if self.p is not None:
                if self.p.poll() is None:
                    self.stop="term_requested";self.p.terminate()
                    try:self.p.wait(timeout=3)
                    except subprocess.TimeoutExpired:
                        self.stop="kill_requested";self.p.kill();self.p.wait(timeout=2)
                self.status=self.p.wait(timeout=1)
                for t in self.threads:t.join(timeout=2)
        finally:
            streams=[]
            for i in range(2):
                r=raw_record(bytes(self.buf[i][:self.caps[i]]));r.update({"overflow":self.overflow[i],"eof":self.eof[i],"read_error":self.errors[i]});streams.append(r)
            event(self.name+"_terminal",{"pid":self.p.pid if self.p else None,"direct_wait_status":self.status,"shutdown":self.stop,"wall_ns":int((time.monotonic()-self.start)*1e9),
                  "stdout":streams[0],"stderr":streams[1],"readers_complete":len(self.threads)==2 and not any(t.is_alive() for t in self.threads)})
            self.terminal_written=True
    def accepted(self,server=False):
        need(self.terminal_written and self.status in ((0,-15) if server else (0,)) and self.stop!="kill_requested" and all(self.eof)
             and not any(self.overflow) and not any(self.errors) and len(self.threads)==2 and not any(t.is_alive() for t in self.threads),"CHILD_TERMINAL_NOT_ACCEPTED")
        if not server:need(self.stop=="none","CHILD_NOT_NATURAL")
        return bytes(self.buf[0]),bytes(self.buf[1])

def clean_env(work,root=None):
    e={"PATH":"/usr/bin:/bin","HOME":str(work/"home"),"TMPDIR":str(work/"tmp"),"LC_ALL":"C","LANG":"C","TZ":"UTC","GH_CONFIG_DIR":str(work/"gh-config"),"GH_PROMPT_DISABLED":"1","NO_COLOR":"1"}
    if root is not None:e["LD_LIBRARY_PATH"]=str(root)
    return e

def bounded_command(name,argv,work,env,outcap=65536,errcap=16384,seconds=30):
    c=Child(name,argv,work,env,outcap,errcap)
    try:c.wait(seconds)
    finally:c.finish()
    return c.accepted()

def hostname_pin_record():
    return {k:os.environ.get(k) for k in ("GITHUB_REPOSITORY","GITHUB_SHA","GITHUB_RUN_ID","GITHUB_RUN_ATTEMPT","GITHUB_JOB","RUNNER_OS","RUNNER_ARCH","ImageOS","ImageVersion")}

SNAPPY_COMPRESSED_CAP=128*1024
SNAPPY_DECODED_CAP=128*1024

def decode_raw_snappy(src,cap=SNAPPY_DECODED_CAP):
    # Raw Snappy block, not framed Snappy or S2 extension. Format description 1.2.2.
    # Exact input consumption and decoded length; never allocate untrusted declared size.
    need(type(src) is bytes and 0<len(src)<=SNAPPY_COMPRESSED_CAP and type(cap) is int and 0<=cap<=SNAPPY_DECODED_CAP,"SNAPPY_INPUT_BOUND")
    i=0;size=0
    for j in range(5):
        need(i<len(src),"SNAPPY_VARINT_TRUNCATED")
        b=src[i];i+=1
        need(j!=4 or b<=15,"SNAPPY_VARINT_U32")
        size|=(b&127)<<(7*j)
        if b<128:break
    else:raise ValueError("SNAPPY_VARINT_LENGTH")
    need(size<=cap,"SNAPPY_DECLARED_OUTPUT_BOUND")
    out=bytearray()
    def take(n):
        nonlocal i
        need(0<=n<=len(src)-i,"SNAPPY_INPUT_TRUNCATED")
        v=src[i:i+n];i+=n;return v
    while i<len(src):
        need(len(out)<size,"SNAPPY_TRAILING_BYTES")
        tag=take(1)[0];kind=tag&3
        if kind==0:
            x=tag>>2
            n=x+1 if x<60 else int.from_bytes(take(x-59),"little")+1
            need(1<=n<=size-len(out),"SNAPPY_LITERAL_OUTPUT_BOUND")
            out.extend(take(n))
        else:
            if kind==1:
                n=4+((tag>>2)&7)
                offset=((tag&224)<<3)|take(1)[0]
            else:
                n=1+(tag>>2)
                offset=int.from_bytes(take(2 if kind==2 else 4),"little")
            need(0<offset<=len(out),"SNAPPY_COPY_OFFSET")
            need(1<=n<=size-len(out),"SNAPPY_COPY_OUTPUT_BOUND")
            for _ in range(n):out.append(out[-offset])
    need(i==len(src) and len(out)==size,"SNAPPY_FINAL_LENGTH")
    return bytes(out)

def snappy_controls():
    # Reference byte vectors derived from golang/snappy v1.0.0 TestDecode/TestDecodeCopy4.
    reference=(
        ("reference-empty","00",b""),
        ("reference-literal","0308ffffff",b"\xff"*3),
        ("reference-extended1","03f002ffffff",b"\xff"*3),
        ("reference-extended2","03f40200ffffff",b"\xff"*3),
        ("reference-extended3","03f8020000ffffff",b"\xff"*3),
        ("reference-extended4","03fc02000000ffffff",b"\xff"*3),
        ("reference-copy1-overlap","0d0c616263641504",b"abcdabcdabcda"),
        ("reference-copy1-offset1","080c616263640101",b"abcddddd"),
        ("reference-copy2","060c61626364060300",b"abcdbc"),
        ("reference-copy4","060c616263640703000000",b"abcdbc"),
        ("reference-literal-overrun","0208ffffff",None),
        ("reference-literal-short","0308ffff",None),
        ("reference-copy1-truncated","0401",None),
        ("reference-copy2-truncated","040200",None),
        ("reference-copy4-truncated","0403000000",None),
        ("reference-zero-offset","080c616263640100",None),
        ("reference-short-output","090c616263640104",None),
        ("reference-offset-too-far","080c616263640105",None),
        ("reference-copy-output-overrun","070c616263640104",None))
    cases=[(name,bytes.fromhex(hexinput),SNAPPY_DECODED_CAP,expected,"reference") for name,hexinput,expected in reference]
    dots=b"."*65536
    cases.append(("reference-copy4-wide",bytes.fromhex("8980040c")+b"pqrs"+bytes.fromhex("f4ffff")+dots+bytes.fromhex("1304000100"),SNAPPY_DECODED_CAP,b"pqrs"+dots+b"pqrs.","reference"))
    cases.extend((
        ("authored-header-truncation",b"\x80",SNAPPY_DECODED_CAP,None,"authored"),
        ("authored-u32-overflow",bytes.fromhex("8080808010"),SNAPPY_DECODED_CAP,None,"authored"),
        ("authored-varint-overlong",bytes.fromhex("848080808000"),SNAPPY_DECODED_CAP,None,"authored"),
        ("authored-declared-cap",bytes.fromhex("818008"),SNAPPY_DECODED_CAP,None,"authored"),
        ("authored-output-exact-cap",bytes.fromhex("0308616263"),3,b"abc","authored"),
        ("authored-output-over-cap",bytes.fromhex("0308616263"),2,None,"authored"),
        ("authored-trailing-byte",bytes.fromhex("01006100"),SNAPPY_DECODED_CAP,None,"authored"),
        ("authored-copy-first",bytes.fromhex("040101"),SNAPPY_DECODED_CAP,None,"authored"),
        ("authored-framed-refusal",bytes.fromhex("ff060000734e61507059"),SNAPPY_DECODED_CAP,None,"authored"),
        ("authored-gzip-refusal",bytes.fromhex("1f8b0800000000000003"),SNAPPY_DECODED_CAP,None,"authored"),
        ("authored-json-literal",bytes.fromhex("081c")+b'{"x": 1}',SNAPPY_DECODED_CAP,b'{"x": 1}',"authored")))
    rows=[]
    for name,data,cap,expected,origin in cases:
        got=None;reason=None
        try:got=decode_raw_snappy(data,cap)
        except ValueError as exc:reason=str(exc)
        ok=(got==expected and (reason is not None)==(expected is None))
        rows.append({"case":name,"origin":origin,"input_bytes":len(data),"input_sha256":sha(data),"input_hex":data.hex() if len(data)<=128 else None,
            "output_cap":cap,"expected_bytes":None if expected is None else len(expected),"expected_sha256":None if expected is None else sha(expected),
            "output_bytes":None if got is None else len(got),"output_sha256":None if got is None else sha(got),"refusal":reason,"pass":ok})
    event("snappy_raw_controls",{"source":"google/snappy 1.2.2 format; golang/snappy v1.0.0 vectors; authored malformed/cap cases","rows":rows})
    need(all(r["pass"] for r in rows),"SNAPPY_CONTROLS_FAILED")

def strict_utf8_json(raw):
    need(type(raw) is bytes and not raw.startswith(b"\xef\xbb\xbf"),"ATTEST_UTF8_BOM")
    # No byte encoding auto-detection, no normalization or reserialization.
    return parse(raw.decode("utf-8",errors="strict"))

def attestation_utf8_controls():
    cases=(
        ("utf8-ascii",b'{"x":1}',{"x":1}),
        ("utf8-nonascii",b'{"x":"\xc3\xa9"}',{"x":"\u00e9"}),
        ("utf8-bom",b"\xef\xbb\xbf"+b'{"x":1}',None),
        ("utf16-le",b"\xff\xfe"+'{"x":1}'.encode("utf-16-le"),None),
        ("utf16-be",b"\xfe\xff"+'{"x":1}'.encode("utf-16-be"),None),
        ("utf16-no-bom",'{"x":1}'.encode("utf-16-le"),None),
        ("utf32-le",b"\xff\xfe\x00\x00"+'{"x":1}'.encode("utf-32-le"),None),
        ("utf32-be",b"\x00\x00\xfe\xff"+'{"x":1}'.encode("utf-32-be"),None),
        ("utf32-no-bom",'{"x":1}'.encode("utf-32-be"),None),
        ("invalid-utf8",b'{"x":"\xff"}',None),
        ("duplicate",b'{"x":1,"x":2}',None),
        ("nonfinite",b'{"x":NaN}',None))
    rows=[]
    for name,raw,expected in cases:
        got=None;reason=None
        try:got=strict_utf8_json(raw)
        except (ValueError,UnicodeError) as exc:reason=type(exc).__name__
        ok=got==expected and ((reason is not None)==(expected is None))
        rows.append({"case":name,"input":raw_record(raw),"expected":expected,"actual":got,"refusal":reason,"pass":ok})
    event("attestation_utf8_controls",{"rows":rows})
    need(all(r["pass"] for r in rows),"ATTEST_UTF8_CONTROLS_FAILED")

def attest(work,archive,gh,env):
    repo,rr=fetch(REPO_API,"api",128*1024);q=strict_utf8_json(repo)
    event("upstream_repo",{"acquisition":rr,"id":q.get("id"),"owner":q.get("owner",{}).get("id"),"full_name":q.get("full_name"),"private":q.get("private")})
    need(q.get("id")==612354784 and q.get("owner",{}).get("id")==134263123 and q.get("full_name")=="ggml-org/llama.cpp" and q.get("private") is False,"ATTEST_REPO")
    api,ar=fetch(ATTEST_API,"api",128*1024)
    # Public API response can contain temporary signed URL credentials: never log the raw body or its values.
    event("attestation_api_preparse",{"acquisition":ar,"scope":"size/hash/headers only; raw API not logged"})
    d=strict_utf8_json(api)
    need(not ar["has_pagination_link"] and type(d.get("attestations")) is list and len(d["attestations"])==1,"ATTEST_UNIQUE")
    a=d["attestations"][0];need(a.get("repository_id")==612354784 and type(a.get("bundle_url")) is str,"ATTEST_ITEM")
    bundle_route=url_allowed(a["bundle_url"],"bundle")
    need(bundle_route["is_json_sn"],"ATTEST_BUNDLE_SUFFIX")
    event("attestation_api_selected",{"repository_id":a["repository_id"],"unique_item_count":1,"bundle_route":bundle_route,"has_inline_bundle":a.get("bundle") is not None})
    compressed,br=fetch(a["bundle_url"],"bundle",SNAPPY_COMPRESSED_CAP)
    # Persist exact bounded compressed response before decoding or JSON interpretation.
    event("attestation_bundle_compressed",{"acquisition":br,"repository_id":a["repository_id"],"raw":raw_record(compressed),"dialect":"raw Snappy"})
    need(br["content_encoding"] in (None,"identity"),"ATTEST_BUNDLE_HTTP_ENCODING")
    bundle=decode_raw_snappy(compressed)
    event("attestation_bundle_decoded",{"compressed_sha256":sha(compressed),"decoded_bytes":len(bundle),"decoded_sha256":sha(bundle)})
    need(bool(bundle) and type(strict_utf8_json(bundle)) is dict,"ATTEST_BUNDLE_JSON")
    bp=work/"attestation.json";write_new(bp,bundle)
    bundle_identity=file_record(bp,SNAPPY_DECODED_CAP)
    need(bundle_identity["bytes"]==len(bundle) and bundle_identity["sha256"]==sha(bundle),"ATTEST_BUNDLE_CUSTODY")
    argv=[str(gh),"attestation","verify",str(archive),"--repo","ggml-org/llama.cpp","--bundle",str(bp),
          "--signer-workflow","ggml-org/llama.cpp/.github/workflows/release-publish.yml","--signer-digest",COMMIT,"--source-digest",COMMIT,
          "--source-ref","refs/heads/master","--cert-oidc-issuer","https://token.actions.githubusercontent.com","--deny-self-hosted-runners",
          "--predicate-type","https://slsa.dev/provenance/v1","--format","json"]
    out,err=bounded_command("attestation_verify",argv,work,env,128*1024,16384,60)
    need(file_record(bp,SNAPPY_DECODED_CAP)==bundle_identity,"ATTEST_BUNDLE_POST_CUSTODY")
    verified=parse(out);need(type(verified) is list and len(verified)==1,"ATTEST_VERIFY_UNIQUE")
    v=verified[0]["verificationResult"];cert=v["signature"]["certificate"];st=v["statement"]
    expected={"sourceRepositoryIdentifier":"612354784","sourceRepositoryOwnerIdentifier":"134263123","sourceRepositoryURI":"https://github.com/ggml-org/llama.cpp",
        "sourceRepositoryOwnerURI":"https://github.com/ggml-org","sourceRepositoryDigest":COMMIT,"sourceRepositoryRef":"refs/heads/master",
        "buildSignerURI":CERT_WORKFLOW,"buildSignerDigest":COMMIT,"buildConfigURI":CERT_WORKFLOW,"buildConfigDigest":COMMIT,
        "runInvocationURI":CERT_RUN,"runnerEnvironment":"github-hosted","issuer":"https://token.actions.githubusercontent.com","buildTrigger":"workflow_run",
        "sourceRepositoryVisibilityAtSigning":"public"}
    need(all(cert.get(k)==x for k,x in expected.items()) and bool(v["verifiedTimestamps"]),"ATTEST_CERT_POLICY")
    need(st.get("predicateType")=="https://slsa.dev/provenance/v1" and sum(x.get("name")==ARCHIVE_NAME and x.get("digest",{}).get("sha256")==ARCHIVE_SHA for x in st["subject"])==1,"ATTEST_SUBJECT")
    event("attestation_accepted",{"certificate":expected,"subject_name":ARCHIVE_NAME,"subject_sha256":ARCHIVE_SHA,"timestamps":v["verifiedTimestamps"]})

class LimitedGzip:
    def __init__(self,f,cap):self.f=f;self.cap=cap;self.n=0
    def read(self,n=-1):
        need(n>=0,"TAR_READ_SIZE");b=self.f.read(min(n,self.cap+1-self.n));self.n+=len(b);need(self.n<=self.cap,"TAR_EXPANSION_BOUND");return b
def archive_unpack(archive,work):
    root=work/"llama-b13368";root.mkdir(mode=0o700);identity_dir(root)
    items={};links={};dirs=0;expanded=0
    with gzip.open(archive,"rb") as gz:
        limited=LimitedGzip(gz,256*1024*1024)
        with tarfile.open(fileobj=limited,mode="r|") as tf:
            for m in tf:
                remaining()
                need(not m.pax_headers and m.sparse is None and not (m.mode&0o7000),"TAR_SPECIAL_METADATA")
                if m.name=="llama-b13368" and m.isdir():
                    dirs+=1;need(dirs==1,"TAR_ROOT_DUP");continue
                parts=m.name.split("/")
                need(len(parts)==2 and parts[0]=="llama-b13368" and SAFE_BASENAME.fullmatch(parts[1]) and parts[1] not in items and len(items)<128,"TAR_PATH")
                name=parts[1];p=root/name
                if m.type in (tarfile.REGTYPE,tarfile.AREGTYPE):
                    need(0<=m.size<=128*1024*1024 and expanded+m.size<=256*1024*1024,"TAR_MEMBER_BOUND")
                    inp=tf.extractfile(m);need(inp is not None,"TAR_MEMBER_READ")
                    with inp:b=inp.read(m.size+1)
                    need(len(b)==m.size,"TAR_MEMBER_LENGTH");expanded+=len(b)
                    write_new(p,b,0o500 if m.mode&0o111 else 0o400)
                    items[name]={"kind":"regular","mode":stat.S_IMODE(m.mode),"bytes":len(b),"sha256":sha(b)}
                elif m.issym():
                    need(m.size==0 and SAFE_BASENAME.fullmatch(m.linkname),"TAR_LINK")
                    links[name]=m.linkname;items[name]={"kind":"symlink","target":m.linkname}
                else:raise ValueError("TAR_TYPE")
        # GNU tar standard zero block padding may remain after the logical end.
        tail=limited.read(10241);need(len(tail)<=10240 and not any(tail) and not limited.read(1),"TAR_TRAILING_CONTENT")
    need(dirs==1,"TAR_ROOT")
    for name,target in links.items():
        cur=target;seen={name}
        for i in range(4):
            need(cur in items and cur not in seen,"TAR_LINK_CHAIN")
            seen.add(cur)
            if items[cur]["kind"]=="regular":break
            cur=items[cur]["target"]
        else:raise ValueError("TAR_LINK_DEPTH")
        need(items[cur]["kind"]=="regular","TAR_LINK_TARGET")
        items[name]["resolved"]=cur;items[name]["sha256"]=items[cur]["sha256"]
    for name,target in links.items():os.symlink(target,root/name)
    fsync_dir(root)
    for name,item in items.items():
        if item["kind"]=="regular":
            r=file_record(root/name,128*1024*1024);need(r["sha256"]==item["sha256"] and r["bytes"]==item["bytes"],"TAR_EXTRACT_CUSTODY")
        else:
            need(os.readlink(root/name)==item["target"] and (root/name).resolve(strict=True)==root/item["resolved"],"TAR_SYMLINK_CUSTODY")
    for name in ("llama-server","libllama.so","libggml.so"):
        need(name in items and (root/name).resolve(strict=True).parent==root,"TAR_NEEDED_MEMBER")
    need(items["llama-server"]["kind"]=="regular" and items["llama-server"]["mode"]&0o111,"TAR_SERVER_MODE")
    for name in ("llama-server","libllama.so","libggml.so"):
        with (root/name).resolve(strict=True).open("rb") as f:head=f.read(20)
        need(len(head)==20 and head[:6]==b"\x7fELF\x02\x01" and head[18:20]==b"\x3e\x00","TAR_ELF_X64")
    event("archive_members",{"root":str(root),"expanded_bytes":expanded,"gzip_total_read":limited.n,"members":items})
    return root,items

def validate_maps(w,root,items,model,server=False):
    names=set()
    for row in w["files"]:
        f=row["file"];p=Path(f["path"])
        if p.is_relative_to(root):
            n=p.name;need(n in items and items[n]["kind"]=="regular" and items[n]["sha256"]==f["sha256"] and items[n]["bytes"]==f["bytes"],"MAPPED_ARCHIVE_MEMBER");names.add(n)
        if p==model:need(f["sha256"]==MODEL_SHA and f["bytes"]==MODEL_SIZE,"MAPPED_MODEL")
    need((root/"libllama.so").resolve(strict=True).name in names and (root/"libggml.so").resolve(strict=True).name in names,"MAPPED_LLAMA_LIBS")
    need(any(x.startswith("libggml-cpu") for x in names),"MAPPED_CPU_BACKEND")
    if server:need("llama-server" in names and any(Path(r["file"]["path"])==model for r in w["files"]),"MAPPED_SERVER_MODEL")

class UnixHTTP(http.client.HTTPConnection):
    def __init__(self,path,timeout):super().__init__("localhost",timeout=timeout);self.path=path
    def connect(self):
        self.sock=socket.socket(socket.AF_UNIX,socket.SOCK_STREAM);self.sock.settimeout(self.timeout);self.sock.connect(str(self.path))
def socket_request(path,endpoint,obj=None,seconds=30):
    need(endpoint in ("/health","/tokenize","/completion"),"LOCAL_ENDPOINT")
    s=path.lstat();need(stat.S_ISSOCK(s.st_mode) and s.st_uid==os.geteuid() and path.parent.resolve(strict=True)==path.parent,"OWNED_SOCKET")
    payload=canon(obj) if obj is not None else b""
    c=UnixHTTP(path,min(seconds,remaining()))
    try:
        c.request("POST" if obj is not None else "GET",endpoint,body=payload if obj is not None else None,headers={"Content-Type":"application/json","Connection":"close"} if obj is not None else {"Connection":"close"})
        res=c.getresponse();raw=res.read(16385);need(len(raw)<=16384 and res.getheader("Content-Encoding","identity")=="identity","LOCAL_RESPONSE_BOUND")
        return res.status,payload,raw
    finally:c.close()

def worker_run(mode,work,root,model,python,env,collector_id,worker_id,idsfile=None):
    argv=[str(python),"-I","-S","-B",str(WORKER),mode,str(root),str(model),collector_id["sha256"]]
    if idsfile is not None:argv.append(str(idsfile))
    need(file_record(WORKER,131072)==worker_id and file_record(MAIN,131072)==collector_id,"WORKER_SOURCE_PRE")
    raw,err=bounded_command("vocab_"+mode,argv,work,env,65536,16384,45)
    need(file_record(WORKER,131072)==worker_id and file_record(MAIN,131072)==collector_id,"WORKER_SOURCE_POST")
    q=parse(raw);need(q["mode"]==mode and q["model_sha256"]==MODEL_SHA and q["native_abi"]["size"]==80 and q["native_abi"]["alignment"]==8,"WORKER_RECEIPT")
    marker=b"AGENTTOOLS_TOKENIZE_COUNT ";marked=[line[len(marker):] for line in err.splitlines() if line.startswith(marker)]
    counts=q["tokenizer_counts"];hashes=q["prompt_id_sha256"]
    need(type(counts) is list and len(counts)==len(marked)==len(FIXTURES) and isinstance(hashes,dict) and set(hashes)==set(ARM_PLAN),"WORKER_TOKEN_COUNTS_SCOPE")
    for raw_count,row,(name,user,k) in zip(marked,counts,FIXTURES):
        need(parse(raw_count)==row and raw_count+b"\n"==canon(row) and row==token_count_record(name,prompt(user).encode("utf-8"),k,row["native_return"])
             and row["accepted"] is True and type(hashes[name]) is str and bool(HEX64.fullmatch(hashes[name])),"WORKER_TOKEN_COUNT_RECEIPT")
    validate_maps(q["maps"],root,ITEMS,model,False)
    return q

def one_server(task,work,root,model,env,ids,items):
    name,user,cap=task;need(prompt_count_valid(len(ids),cap),"SERVER_PROMPT_CAPACITY")
    prefix=FIXTURE_EVENT_PREFIX[name];sd=work/name;sd.mkdir(mode=0o700);identity_dir(sd);path=sd/"s.sock"
    need(len(os.fsencode(path))<100 and not path.exists(),"SOCKET_PATH")
    server=root/"llama-server"
    argv=[str(server),"--model",str(model),"--host",str(path),"--ctx-size",str(CONTEXT_TOKEN_CAP),"--threads","2","--threads-batch","2","--batch-size","64","--ubatch-size","64",
          "--parallel","1","--n-gpu-layers","0","--device","none","--load-mode","mmap","--no-context-shift","--no-cont-batching","--cache-ram","0","--no-cache-idle-slots",
          "--no-warmup","--no-webui","--no-agent","--no-webui-mcp-proxy","--timeout","30"]
    c=Child(prefix+"_server",argv,sd,env,16384,16384)
    server_end=time.monotonic()+75
    def server_remain():
        r=server_end-time.monotonic();need(r>0,"SERVER_WALL_BOUND");return min(r,remaining())
    try:
        end=time.monotonic()+min(30,server_remain());ready=False
        while time.monotonic()<end:
            c.check_alive()
            if path.exists():
                try:
                    status,_,raw=socket_request(path,"/health",seconds=1)
                    if status==200 and parse(raw)=={"status":"ok"}:ready=True;break
                    need(status==503,"HEALTH_STATUS")
                except (ConnectionRefusedError,FileNotFoundError,TimeoutError):pass
            time.sleep(.1)
        need(ready,"SERVER_READY")
        event(prefix+"_health",{"status":status,"response":raw_record(raw)})
        pre=mapped_witness(c.p.pid,server,root,model);validate_maps(pre,root,items,model,True);event(prefix+"_maps_pre",pre);server_remain()
        tokenize={"content":prompt(user),"add_special":False,"parse_special":True,"with_pieces":False}
        status,sent,raw=socket_request(path,"/tokenize",tokenize,seconds=min(30,server_remain()))
        event(prefix+"_tokenize",{"status":status,"request":raw_record(sent),"response":raw_record(raw)})
        need(status==200 and parse(raw)=={"tokens":ids},"SERVER_NATIVE_TOKENIZE_PARITY")
        req={"prompt":ids,"return_tokens":True,"stream":False,"n_predict":cap,"temperature":0,"seed":42,"top_k":1,"top_p":1,"min_p":0,
             "repeat_penalty":1,"presence_penalty":0,"frequency_penalty":0,"dry_multiplier":0,"cache_prompt":False,"ignore_eos":False,
             "stop":[],"logit_bias":[],"id_slot":0,"n_probs":0,"samplers":["top_k","temperature"],"backend_sampling":False,"t_max_predict_ms":0,
             "grammar":ARM_PLAN[name]["grammar"],"grammar_lazy":False}
        status,sent,raw=socket_request(path,"/completion",req,seconds=min(30,server_remain()))
        event(prefix+"_completion",{"status":status,"request":raw_record(sent),"response":raw_record(raw)})
        need(status==200,"COMPLETION_STATUS");q=parse(raw)
        need(type(q["tokens"]) is list and 1<=len(q["tokens"])<=cap and all(type(x) is int and x>=0 for x in q["tokens"]),"COMPLETION_RAW_TOKENS")
        need(q["stop"] is True and q["truncated"] is False and q["stop_type"] in ("eos","limit") and q["stopping_word"]=="" and q["id_slot"]==0 and type(q["content"]) is str,"COMPLETION_STOP")
        need(q["tokens_evaluated"]==len(ids) and q["tokens_predicted"]==len(q["tokens"]) and q["timings"]["cache_n"]==0
             and q["timings"]["prompt_n"]==len(ids) and q["timings"]["predicted_n"]==len(q["tokens"]) and "draft_n" not in q["timings"],"COMPLETION_COUNTERS")
        g=q["generation_settings"]
        for k in ("temperature","seed","top_k","top_p","min_p","repeat_penalty","presence_penalty","frequency_penalty","dry_multiplier","ignore_eos","stream","stop","logit_bias","n_probs","n_predict","samplers","backend_sampling"):
            need(type(g[k]) is type(req[k]) or type(g[k]) in (int,float) and type(req[k]) in (int,float),"GENERATION_SETTING_TYPE")
            need(g[k]==req[k],"GENERATION_SETTING_MISMATCH")
        need(type(g["grammar"]) is str and g["grammar"]==req["grammar"] and g["grammar_lazy"] is False and g["grammar_triggers"]==[]
             and g["lora"]==[] and g["backend_sampling"] is False and g["speculative.types"] in ("","none"),"GENERATION_EXTRA")
        c.check_alive();post=mapped_witness(c.p.pid,server,root,model);validate_maps(post,root,items,model,True);event(prefix+"_maps_post",post)
        need(pre["pid"]==post["pid"] and pre["starttime"]==post["starttime"] and pre["exe"]==post["exe"],"SERVER_PROCESS_IDENTITY")
        server_remain()
        return q
    finally:
        c.finish(terminate=True)
        c.accepted(server=True)

def current_resources(root):
    with open("/proc/meminfo","rb") as f:b=f.read(16385)
    need(len(b)<=16384,"RESOURCE_MEMINFO")
    m=re.search(rb"^MemAvailable:\s+([0-9]+) kB$",b,re.M);need(m is not None,"RESOURCE_MEM_AVAILABLE")
    ram=int(m.group(1))*1024;disk=shutil.disk_usage(root).free
    event("resources",{"available_ram_bytes":ram,"free_disk_bytes":disk,"cpu_affinity_count":len(os.sched_getaffinity(0))})
    need(ram>=4*1024**3 and disk>=2*1024**3 and len(os.sched_getaffinity(0))>=2,"RESOURCE_FLOORS")

def main():
    global RECEIPT,OWNER,ITEMS
    need(os.geteuid()!=0 and platform.machine()=="x86_64" and sys.platform=="linux","HOST_ARCH_UID")
    target=receipt_path();target.mkdir(mode=0o700);owner=identity_dir(target)
    RECEIPT=target;OWNER=owner
    collector_id=file_record(MAIN,131072);worker_id=file_record(WORKER,131072)
    event("owned_marker",{"owner":list(owner),"run_id":os.environ["GITHUB_RUN_ID"],"collector":collector_id,"worker":worker_id})
    event("scope",{"status":"PUBLIC_AUTHORED_GRAMMAR_PAIRED_DEV_ONLY","ordinary_provider_trust":True,"full_abi_closure":False,"local_c0":False,"heldout":False,"uplift_claim":False,
          "no_paid_calls":True,"no_artifacts":True,"no_apt_or_compile":True,"os_egress_isolated":False,"no_tools_executed":True,"design_seed":DESIGN_SEED,"prompt_token_capacity":PROMPT_TOKEN_CAP,"context_token_capacity":CONTEXT_TOKEN_CAP,
          "route_descriptions":ROUTES,"pairs":PAIR_PLAN,"arms":ARM_PLAN,"fixtures":[{"id":n,"prompt":raw_record(prompt(u).encode()),"n_predict":k} for n,u,k in FIXTURES]})
    prov=hostname_pin_record();need(prov["GITHUB_REPOSITORY"]=="MarketingPip/AgentTools" and prov["GITHUB_RUN_ATTEMPT"]=="1" and prov["RUNNER_OS"]=="Linux" and prov["RUNNER_ARCH"]=="X64" and prov["ImageVersion"] and prov["ImageOS"],"PROVIDER")
    event("provider",prov);current_resources(target)
    work=Path(tempfile.mkdtemp(prefix="atsmol-",dir="/tmp"));identity_dir(work)
    for x in ("home","tmp","gh-config"):(work/x).mkdir(mode=0o700)
    env=clean_env(work)
    python=Path("/usr/bin/python3").resolve(strict=True);gh=Path("/usr/bin/gh").resolve(strict=True)
    need(python==Path(sys.executable).resolve(strict=True) and python.parent==Path("/usr/bin") and gh.parent==Path("/usr/bin"),"HOST_TOOL_PATH")
    py_id=file_record(python,128*1024*1024);gh_id=file_record(gh,128*1024*1024)
    version,_=bounded_command("gh_version",[str(gh),"--version"],work,env,4096,4096,10)
    event("host_tools",{"python":py_id,"gh":gh_id,"python_version":sys.version,"gh_version":raw_record(version),"platform":platform.system(),"release":platform.release()})
    need(bool(re.fullmatch(rb"gh version 2\.106\.0(?: \([^\r\n]+\))?",version.splitlines()[0] if version.splitlines() else b"")),"GH_ATTESTATION_DIALECT_VERSION")
    snappy_controls()
    attestation_utf8_controls()
    model_route_controls()
    event_kind_controls()
    paired_controls()
    token_capacity_controls()
    model_admission=model_head_admission()
    archive=work/ARCHIVE_NAME;model=work/MODEL_NAME
    archive_rec,route=fetch(ARCHIVE_URL,"archive",ARCHIVE_SIZE,archive,ARCHIVE_SHA);event("archive_payload",{"file":archive_rec,"acquisition":route})
    attest(work,archive,gh,env)
    need(file_record(archive,ARCHIVE_SIZE)==archive_rec and file_record(gh,128*1024*1024)==gh_id,"ATTEST_POST_CUSTODY")
    model_rec,route=fetch(MODEL_URL,"model",MODEL_SIZE,model,MODEL_SHA,model_admission=model_admission);event("model_payload",{"file":model_rec,"acquisition":route})
    root,ITEMS=archive_unpack(archive,work)
    need(file_record(archive,ARCHIVE_SIZE)==archive_rec and file_record(model,MODEL_SIZE)==model_rec,"ARTIFACT_POST_UNPACK")
    env=clean_env(work,root)
    soft,hard=resource.getrlimit(resource.RLIMIT_AS);limit=6*1024**3
    need(soft in (-1,resource.RLIM_INFINITY) or soft>=limit,"AS_SOFT_FLOOR")
    need(hard in (-1,resource.RLIM_INFINITY) or hard>=limit,"AS_HARD_FLOOR")
    resource.setrlimit(resource.RLIMIT_AS,(limit,hard));resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    event("native_limits",{"rlimit_as":list(resource.getrlimit(resource.RLIMIT_AS)),"rlimit_core":list(resource.getrlimit(resource.RLIMIT_CORE)),"server_threads":2})
    tokens=worker_run("tokenize",work,root,model,python,env,collector_id,worker_id)
    need(set(tokens["prompt_tokens"])=={x[0] for x in FIXTURES},"PROMPT_IDS_SCOPE")
    for row,(name,user,cap) in zip(tokens["tokenizer_counts"],FIXTURES):
        ids=tokens["prompt_tokens"][name]
        need(type(ids) is list and prompt_count_valid(len(ids),cap) and len(ids)==row["native_return"] and all(type(t) is int and 0<=t<tokens["vocab_size"] for t in ids)
             and sha(canon(ids))==tokens["prompt_id_sha256"][name],"PROMPT_IDS")
    for p in PAIR_PLAN:
        a=p["arms"]["baseline"];b=p["arms"]["constrained"]
        need(tokens["prompt_tokens"][a]==tokens["prompt_tokens"][b] and tokens["prompt_id_sha256"][a]==tokens["prompt_id_sha256"][b],"PAIRED_IDENTICAL_PROMPT_IDS")
    need(any(x["is_eog"] is True and x["piece_false_hex"]=="" for x in tokens["controls"]) and any(x["is_eog"] is False for x in tokens["controls"]),"NATIVE_VOCAB_CONTROLS")
    results={}
    for task in FIXTURES:
        need(file_record(model,MODEL_SIZE)==model_rec,"MODEL_PRE_TASK")
        results[task[0]]=one_server(task,work,root,model,env,tokens["prompt_tokens"][task[0]],ITEMS)
        need(file_record(model,MODEL_SIZE)==model_rec,"MODEL_POST_TASK")
    idsfile=work/"observed-ids.json";write_new(idsfile,canon({k:v["tokens"] for k,v in results.items()}))
    pieces=worker_run("pieces",work,root,model,python,env,collector_id,worker_id,idsfile)
    need(set(pieces["pieces"])==set(results) and pieces["vocab_size"]==tokens["vocab_size"],"NATIVE_PIECES_SCOPE")
    need(pieces["tokenizer_counts"]==tokens["tokenizer_counts"] and pieces["prompt_id_sha256"]==tokens["prompt_id_sha256"],"WORKER_TOKENIZE_REOBSERVATION")
    positives=0;checks=[]
    for name,user,cap in FIXTURES:
        q=results[name];rows=pieces["pieces"][name];ids=q["tokens"]
        need([r["id"] for r in rows]==ids and [r["index"] for r in rows]==list(range(len(ids))),"NATIVE_PIECES_IDS")
        eogs=[r["is_eog"] for r in rows];need(all(type(x) is bool for x in eogs),"NATIVE_EOG_TYPE")
        need(not any(eogs[:-1]) and eogs[-1]==(q["stop_type"]=="eos"),"NATIVE_EOG_STOP")
        if eogs[-1]:need(rows[-1]["piece_false_hex"]=="","EOG_VISIBLE_PIECE")
        rendered=b"".join(bytes.fromhex(r["piece_false_hex"]) for r in rows)
        need(rendered==q["content"].encode("utf-8"),"NATIVE_PIECE_CONTENT")
        if q["stop_type"]=="limit":need(len(ids)==cap,"LIMIT_TOKEN_COUNT")
        if eogs[-1]:positives+=1
        checks.append({"id":name,"tokens":ids,"native_pieces":rows,"stop_type":q["stop_type"],"rendered":raw_record(rendered),"n_predict":cap})
    event("native_eog_checks",{"rows":checks,"eog_positive_count":positives,"limit_count":len(checks)-positives,"no_forced_limit_calibration_in_pairs":True})
    # All eight structurally valid arm receipts score, including valid token-limit stops.
    # Any transport/native custody failure invalidates the entire experiment; no subset estimate.
    scored=[]
    for p in PAIR_PLAN:
        a=p["arms"]["baseline"];b=p["arms"]["constrained"]
        base=route_score(results[a]["content"],ARM_PLAN[a]);con=route_score(results[b]["content"],ARM_PLAN[b])
        scored.append({"pair_id":p["id"],"expected_route":p["expected_route"],"baseline_run":a,"constrained_run":b,
                       "baseline":base,"constrained":con,"baseline_success":base["success"],"constrained_success":con["success"],
                       "baseline_stop":results[a]["stop_type"],"constrained_stop":results[b]["stop_type"],
                       "constrained_exact_grammar_text":results[b]["content"] in ROUTES,
                       "constrained_grammar_prefix_valid":any(x.startswith(results[b]["content"]) for x in ROUTES),
                       "constrained_eog_language_violation":results[b]["stop_type"]=="eos" and results[b]["content"] not in ROUTES})
    format_rows=[{"baseline_success":r["baseline"]["format_valid"],"constrained_success":r["constrained"]["format_valid"]} for r in scored]
    semantic=paired_counts(scored);format_summary=paired_counts(format_rows)
    conditional={}
    for arm in ("baseline","constrained"):
        correct=semantic[arm+"_correct"];valid=format_summary[arm+"_correct"]
        conditional[arm]={"correct":correct,"valid":valid,"ratio":correct/valid if valid else None}
    event("paired_scores",{"rows":scored,"joint_semantic_summary":semantic,"format_summary":format_summary,
                          "semantic_given_format_descriptive_only":conditional,"grammar_exact_text_count":sum(r["constrained_exact_grammar_text"] for r in scored),
                          "grammar_prefix_violation_count":sum(not r["constrained_grammar_prefix_valid"] for r in scored),
                          "grammar_eog_language_violation_count":sum(r["constrained_eog_language_violation"] for r in scored),
                          "scoring":"exact offered identifier plus ASCII whitespace trim only; invalid format counts joint failure",
                          "native_eog_count":positives,"no_heldout":True,"no_generalized_uplift":True})
    need(file_record(python,128*1024*1024)==py_id and file_record(gh,128*1024*1024)==gh_id and file_record(archive,ARCHIVE_SIZE)==archive_rec and file_record(model,MODEL_SIZE)==model_rec and file_record(MAIN,131072)==collector_id and file_record(WORKER,131072)==worker_id,"FINAL_CUSTODY")
    event("result",{"status":"PUBLIC_NATIVE_GRAMMAR_PAIRED_DEV_RECEIPT_PENDING_INDEPENDENT_REVIEW","fixture_count":8,"pair_count":4,
                    "native_eog_positives":positives,"heldout":False,"uplift":False,"full_abi_closure":False})
    return 0

def validate_log():
    target=receipt_path();s=target.lstat();owner=identity_dir(target)
    paths=sorted(target.iterdir());need(0<len(paths)<=128,"LOG_COUNT")
    rows=[];total=0
    for i,p in enumerate(paths):
        need(p.name==("%04d.json"%i),"LOG_SEQUENCE")
        raw,r=read_regular(p,LOG_CAP);f=r["fingerprint"]
        need(stat.S_IMODE(f[2])==0o400 and f[6]==os.geteuid() and f[8]==1,"LOG_FILE_OWNER")
        total+=len(raw);need(total<=LOG_CAP-16384,"LOG_TOTAL")
        row=parse(raw);need(row["seq"]==i and type(row["kind"]) is str and canon(row)==raw,"LOG_ROW")
        rows.append({"raw":raw_record(raw)})
    marker=parse(base64.b64decode(rows[0]["raw"]["base64"]))
    need(marker["kind"]=="owned_marker" and marker["data"]["owner"]==list(owner) and marker["data"]["run_id"]==os.environ["GITHUB_RUN_ID"]
         and marker["data"]["collector"]==file_record(MAIN,131072) and marker["data"]["worker"]==file_record(WORKER,131072),"LOG_MARKER")
    # Avoid nested b64 amplification: embed canonical journal rows directly, independently hash each.
    decoded=[parse(base64.b64decode(r["raw"]["base64"])) for r in rows]
    payload=canon({"status":"COMPLETE" if decoded[-1]["kind"]=="result" else "HOLD","owner":list(owner),"rows":decoded,"row_sha256":[r["raw"]["sha256"] for r in rows]})
    need(len(payload)<=LOG_CAP and fp(s)==fp(target.lstat()),"LOG_PAYLOAD_OR_DIR_CUSTODY")
    print("AGENTTOOLS_PUBLIC_SMOL_RECEIPT "+json.dumps({"bytes":len(payload),"sha256":sha(payload)},sort_keys=True))
    count=(len(payload)+11999)//12000
    for i in range(count):print("AGENTTOOLS_PUBLIC_SMOL_CHUNK %d/%d %s"%(i+1,count,base64.b64encode(payload[i*12000:(i+1)*12000]).decode("ascii")))
    print("AGENTTOOLS_PUBLIC_SMOL_END "+sha(payload))
    return 0
if __name__=="__main__":
    if sys.argv[1:]==["--validate-log"]:raise SystemExit(validate_log())
    need(len(sys.argv)==1,"ARGUMENTS")
    def interrupted(sig,frame):raise KeyboardInterrupt()
    signal.signal(signal.SIGINT,interrupted);signal.signal(signal.SIGTERM,interrupted)
    try:raise SystemExit(main())
    except BaseException as exc:
        if isinstance(exc,SystemExit):raise
        if RECEIPT is not None:
            try:event("failure",{"status":"HOLD","reason":str(exc) if isinstance(exc,ValueError) and re.fullmatch(r"[A-Z0-9_]{1,100}",str(exc)) else type(exc).__name__})
            except Exception:pass
        raise SystemExit(2)
