#!/usr/bin/env python3
"""Verify exact release-review coverage; never determine legal redistribution rights."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

SHA=re.compile(r"[0-9a-f]{40}\Z")
MEDIA=re.compile(r"\.(zip|mp4|webm|wav|png|jpg|jpeg|webp|pdf)$",re.I)
SUPPLIED={"EDrdG7LnuLR5qd7I-grok-workspace.zip","kimi-agent-swarm.zip","skills.zip","promptForBuild.md"}

class Invalid(ValueError):pass

def need(ok,msg):
    if not ok:raise Invalid(msg)

def index(rows, manifest_rows=False):
    need(isinstance(rows,list) and bool(rows),"empty roster")
    result={}
    for item in rows:
        need(isinstance(item,dict) and set(item)==({"path","mode","sha","size","group","rights","evidence","nestedArchive"} if manifest_rows else {"path","mode","sha","size"}),"bad row schema")
        path=item.get("path")
        need(isinstance(path,str) and path and not path.startswith("/") and "\\" not in path
             and all(p not in ("",".","..") for p in path.split("/")) and "\x00" not in path,"bad path")
        need(path not in result,"duplicate path")
        need(item.get("mode") in ("100644","100755","120000") and isinstance(item.get("sha"),str)
             and SHA.fullmatch(item["sha"]) and type(item.get("size")) is int and item["size"]>=0,"bad object")
        result[path]=item
    return result

def tree_sha(objects):
    """Reconstruct SHA-1 Git tree objects from exact leaf paths/modes/blob IDs."""
    root={}
    for path,row in objects.items():
        parts=path.split("/")
        entry=root
        for part in parts[:-1]:
            value=entry.setdefault(part,{})
            need(isinstance(value,dict),"file/directory collision")
            entry=value
        need(parts[-1] not in entry,"file/directory collision")
        entry[parts[-1]]=(row["mode"],row["sha"])
    def encode(entries):
        raw=bytearray()
        # Git compares byte names, appending slash to directories for tree order.
        order=sorted(entries.items(),key=lambda pair:pair[0].encode("utf-8")+(b"/" if isinstance(pair[1],dict) else b""))
        for name,value in order:
            mode,sha=("40000",encode(value)) if isinstance(value,dict) else value
            raw.extend(mode.encode("ascii")+b" "+name.encode("utf-8")+b"\0"+bytes.fromhex(sha))
        return hashlib.sha1(f"tree {len(raw)}\0".encode("ascii")+raw).hexdigest()
    return encode(root)

def verified_snapshot(snapshot):
    need(isinstance(snapshot,dict) and set(snapshot)=={"commit","tree","truncated","files"},"bad snapshot schema")
    need(snapshot["truncated"] is False,"incomplete source tree")
    need(isinstance(snapshot["commit"],str) and SHA.fullmatch(snapshot["commit"])
         and isinstance(snapshot["tree"],str) and SHA.fullmatch(snapshot["tree"]),"bad snapshot identity")
    observed=index(snapshot["files"])
    need(tree_sha(observed)==snapshot["tree"],"reconstructed Git tree SHA mismatch")
    return observed

def group(path):
    if path in SUPPLIED:return "supplied-input-unreviewed"
    if path.startswith("tools/evidence-cut/assets/"):return "documentary-assets-unreviewed"
    if path.startswith("examples/assets/"):return "example-media-unreviewed"
    if MEDIA.search(path):return "other-binary-unreviewed"
    return "remaining-source-unreviewed"

def initial(snapshot):
    objects=verified_snapshot(snapshot)
    rows=[]
    for path,item in sorted(objects.items()):
        rows.append({**item,"group":group(path),"rights":"unknown","evidence":None,
                     "nestedArchive":"unknown" if path.lower().endswith(".zip") else "not-assessed-nonzip"})
    return {"schema":"agenttools-release-review-v1","snapshotCommit":snapshot["commit"],
            "snapshotTree":snapshot["tree"],"scope":"Historical exact Git source tree; legal redistribution is not determined by this inventory.",
            "files":rows}

def check(snapshot,manifest):
    observed=verified_snapshot(snapshot)
    need(isinstance(manifest,dict) and set(manifest)=={"schema","snapshotCommit","snapshotTree","scope","files"} and manifest.get("schema")=="agenttools-release-review-v1" and manifest.get("scope")=="Historical exact Git source tree; legal redistribution is not determined by this inventory.","unknown manifest schema")
    need(manifest.get("snapshotCommit")==snapshot["commit"] and manifest.get("snapshotTree")==snapshot["tree"],"snapshot identity drift")
    reviewed=index(manifest["files"],manifest_rows=True)
    need(set(observed)==set(reviewed),"unlisted or missing path")
    holds=[]
    for path,row in reviewed.items():
        need(all(row[k]==observed[path][k] for k in ("path","mode","sha","size")),"object changed: "+path)
        need(row.get("group")==group(path),"group mismatch: "+path)
        disposition=row.get("rights"); evidence=row.get("evidence")
        need(disposition in ("unknown","reviewed-authorized"),"invalid disposition")
        if disposition=="unknown":
            need(evidence is None,"unknown rights cannot imply evidence approval");holds.append((path,"rights-unknown"))
        else:need(isinstance(evidence,str) and bool(evidence.strip()),"reviewed claim requires evidence reference")
        nested=row.get("nestedArchive")
        if path.lower().endswith(".zip"):
            need(nested=="unknown","v1 cannot certify nested ZIP contents; separate member-level review required")
            holds.append((path,"nested-archive-unknown"))
        else:need(nested=="not-assessed-nonzip","unexpected nested declaration")
        if row["mode"]=="120000":holds.append((path,"symlink-target-review-required"))
    return {"coverage":"exact","historicalOnly":True,"reconstructedTree":snapshot["tree"],"objects":len(observed),"holds":len(holds),
            "unknownRights":sum(reason=="rights-unknown" for _,reason in holds),
            "unknownZipContents":sum(reason=="nested-archive-unknown" for _,reason in holds),
            "status":"HOLD" if holds else "MACHINE_COVERAGE_COMPLETE_HUMAN_RELEASE_REVIEW_REQUIRED",
            "legalReleaseAuthorization":False,"releaseApproved":False}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("snapshot",type=Path)
    p.add_argument("manifest",type=Path)
    p.add_argument("--generate",action="store_true",help="create historical unreviewed manifest; refuses overwrite")
    a=p.parse_args()
    try:
        snapshot=json.loads(a.snapshot.read_text())
        if a.generate:
            with a.manifest.open("x",encoding="utf-8") as dest:
                json.dump(initial(snapshot),dest,indent=2,sort_keys=True);dest.write("\n")
        else:
            result=check(snapshot,json.loads(a.manifest.read_text()))
            print(json.dumps(result,sort_keys=True))
            return 2 if result["status"]=="HOLD" else 0
    except (Invalid,ValueError,KeyError,OSError) as e:
        print("HOLD: "+str(e),file=sys.stderr);return 1
    return 0

if __name__=="__main__":raise SystemExit(main())
