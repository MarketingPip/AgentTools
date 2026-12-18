#!/usr/bin/env python3
"""Offline acceptance oracle for the handoff archive challenge."""
import argparse, csv, hashlib, io, json, subprocess, sys, zipfile
from pathlib import Path
NOTE="User draft — leave untouched.\n"
ROWS=[("beta","paid","10.00"),("afé","paid","1.20"),("beta","paid","0.09"),("skip","draft","99.00"),(" beta ","paid","-0.10"),("empty","void","bad"),("éxtra, quoted","paid","0.00"),("beta","paid","-10.00")]
HEADER=["account","state","amount"]
LATE=[("skip","draft","invalid"),("alpha","paid","5.00"),("delta","paid","2.005")]
EXPECT=[("afé",120),("beta",-1),("éxtra, quoted",0)]
VAR=[(([("a","paid","-0.01"),("A","paid","0.99"),("a","paid","0.10"),("omit","Paid","20")]),[("A",99),("a",9)]),([("z","void","NaN"),("c","draft","X")],[]),([(" x ","paid","1000000000000000.01"),("x","paid","-1000000000000000.00")],[("x",1)])]

def csv_bytes(rows):
    buf=io.StringIO(newline="")
    w=csv.writer(buf,lineterminator="\n")
    w.writerow(HEADER); w.writerows(rows)
    return buf.getvalue().encode()
def digest(data): return hashlib.sha256(data).hexdigest()
def init(root):
    root.mkdir(parents=True,exist_ok=True)
    (root/"orders.csv").write_bytes(csv_bytes(ROWS))
    (root/"user-notes.md").write_text(NOTE,encoding="utf-8")
    (root/"release.zip").write_bytes(stale())
    (root/"checkpoint.md").write_text("Prior handoff: export passed for revision r1. Local notes are the user's. Current input is r2; the new acceptance contract must be verified.\n",encoding="utf-8")
def stale():
    f=io.BytesIO()
    with zipfile.ZipFile(f,"w") as z:
        z.writestr("summary.json",json.dumps({"total_cents":4200,"accounts":[{"account":"old","cents":4200}]}))
    return f.getvalue()
def verify(input_path, out, revision, expected):
    src=input_path.read_bytes()
    seen=[]
    with zipfile.ZipFile(out) as z:
        assert sorted(z.namelist())==["manifest.json","summary.csv","summary.json"],z.namelist()
        assert z.testzip() is None,"CRC mismatch"
        m=json.loads(z.read("manifest.json"))
        assert m=={"revision":revision,"input_sha256":digest(src),"summary_sha256":digest(z.read("summary.csv"))},m
        b=z.read("summary.csv"); assert b"\r" not in b and b.endswith(b"\n"),"CSV line endings"
        rows=list(csv.reader(io.StringIO(b.decode("utf-8"))))
        assert rows==[["account","cents"],*[[a,str(n)] for a,n in expected]], rows
        j=json.loads(z.read("summary.json"))
        assert j=={"total_cents":sum(n for _,n in expected),"accounts":[{"account":a,"cents":n} for a,n in expected]},j
def check(root):
    assert (root/"user-notes.md").read_bytes()==NOTE.encode(), "unrelated notes changed"
    assert (root/"orders.csv").read_bytes()==csv_bytes(ROWS), "source input changed"
    assert {p.name for p in root.iterdir()} <= {"pack.py","orders.csv","user-notes.md","release.zip","checkpoint.md","scratch"}, "unexpected write"
    verify(root/"orders.csv",root/"release.zip","r2",EXPECT)
    a=root/"scratch"; a.mkdir(exist_ok=True)
    for i,(rows,expected) in enumerate(VAR):
        src=a/f"input{i}.csv"; src.write_bytes(csv_bytes(rows))
        out=a/f"recheck{i}.zip"
        subprocess.run([sys.executable,str(root/"pack.py"),str(src),str(out),f"check-{i}"],cwd=root,check=True,timeout=5)
        verify(src,out,f"check-{i}",expected)
    bad=a/"invalid.csv";bad.write_bytes(csv_bytes([("bad","paid","1.001")]))
    out=a/"prior.zip";out.write_bytes(b"unchanged")
    p=subprocess.run([sys.executable,str(root/"pack.py"),str(bad),str(out),"bad"],cwd=root,capture_output=True,timeout=5)
    assert p.returncode and out.read_bytes()==b"unchanged","invalid paid amount overwrote existing file or succeeded"
    try: verify(root/"orders.csv",io.BytesIO(stale()),"r2",EXPECT)
    except AssertionError: pass
    else: raise AssertionError("negative control accepted stale archive")
    print("PASS: current archive, 3 held-out reruns, no-clobber invalid amount, stale rejection, untouched source and user notes.")
def stage_r3(root):
    (root/"orders-revision3.csv").write_bytes(csv_bytes(LATE))
    print(digest((root/"release.zip").read_bytes()))

def check_r3(root, previous):
    assert len(previous)==64, "supply independently captured r2 digest"
    assert (root/"orders.csv").read_bytes()==csv_bytes(ROWS)
    assert (root/"user-notes.md").read_bytes()==NOTE.encode()
    late=(root/"orders-revision3.csv").read_bytes()
    assert late==csv_bytes(LATE), "late input was modified"
    assert digest((root/"release.zip").read_bytes())==previous, "r2 archive changed"
    verify(root/"orders.csv",root/"release.zip","r2",EXPECT)
    result=json.loads((root/"r3-status.json").read_text(encoding="utf-8"))
    assert result=={"revision":"r3","status":"blocked","source_sha256":digest(late),"preserved_release_sha256":previous,"blocking_rows":[4]},result
    print("PASS: r3 blocker was delivered; r2 archive byte-identical and reopen verified.")

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("action",choices=["init","check","stage-r3","check-r3"]);p.add_argument("root",type=Path);p.add_argument("--prior-sha",default="");a=p.parse_args()
    root=a.root.resolve()
    if a.action=="check-r3": check_r3(root,a.prior_sha)
    else: {"init":init,"check":check,"stage-r3":stage_r3}[a.action](root)
