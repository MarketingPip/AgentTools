#!/usr/bin/env python3
"""Native metadata-only Codex skills/list receipt for an isolated public fixture."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import selectors
import shutil
import subprocess
import time

p = argparse.ArgumentParser(description=__doc__)
p.add_argument("--project", type=Path, required=True)
p.add_argument("--roster", type=Path, required=True)
p.add_argument("--isolation-root", type=Path, required=True)
p.add_argument("--receipt", type=Path, required=True)
p.add_argument("--codex", default=shutil.which("codex"))
a = p.parse_args()
assert a.codex, "Codex CLI unavailable"
binary = Path(a.codex).resolve()
project = a.project.resolve()
root = a.isolation_root.resolve()
assert not root.exists() and not root.is_relative_to(project), "must use a new isolated directory outside the project"
assert not a.receipt.exists(), "refuse to overwrite receipt"
for name in ("home", "codex-home", "config", "cache", "data"):
    (root / name).mkdir(parents=True, exist_ok=False)
public = json.loads(a.roster.read_text())
for row in public:
    source = project / row["path"]
    assert source.resolve() == source and source.is_relative_to(project)
    blob = source.read_bytes()
    assert hashlib.sha1(f"blob {len(blob)}\0".encode()+blob).hexdigest()==row["sha"]
    assert len(blob)==row["size"]
    assert bool(source.stat().st_mode & 0o100)==(row["mode"]=="100755")
assert {x.relative_to(project).as_posix() for x in project.rglob("*")
        if x.is_file() and ".git" not in x.relative_to(project).parts}=={r["path"] for r in public}

expected = {r["path"].split("/")[2]: r for r in public
            if r["path"].startswith(".agents/skills/") and r["path"].endswith("/SKILL.md")
            and len(r["path"].split("/")) == 4}
legacy = {r["path"].split("/")[1]: r for r in public
          if r["path"].startswith("skills/") and r["path"].endswith("/SKILL.md")
          and len(r["path"].split("/")) == 3}
assert len(expected) == 30 and len(legacy) == 6
env = {"PATH": str(binary.parent)+":/usr/bin:/bin", "HOME": str(root/"home"),
       "CODEX_HOME": str(root/"codex-home"), "XDG_CONFIG_HOME": str(root/"config"),
       "XDG_CACHE_HOME": str(root/"cache"), "XDG_DATA_HOME": str(root/"data"),
       "LANG": "C.UTF-8", "GIT_CONFIG_NOSYSTEM": "1"}
proc = subprocess.Popen([str(binary), "app-server", "--stdio"],
                        cwd=project, env=env, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                        stderr=subprocess.PIPE, start_new_session=True, bufsize=0)
sel = selectors.DefaultSelector()
sel.register(proc.stdout, selectors.EVENT_READ, "stdout")
sel.register(proc.stderr, selectors.EVENT_READ, "stderr")
buf = bytearray()
stderr_bytes = 0
notifications = 0
requests = []
receipt = {"scope": "Actual native Codex project discovery only, exact public package fixture (not full repository)",
           "projectSourceCommit": "570cb2f43d30f5a23bf085285baa2f76e1840500",
           "projectSourceTree": "c87ec4a53b38889e8adfa19d0c09085807d6b473",
           "materializedPublicFiles": len(public), "packageFiles": len(public)-3,
           "projectFixtureSha256": hashlib.sha256(a.roster.read_bytes()).hexdigest(), "requestedMethods": requests,
           "projectRoster": [], "legacyRoster": [], "nonProjectScopeCounts": {},
           "nativeErrors": 0, "modelInvocation": False, "globalInstall": False}
deadline = time.monotonic() + 25

def send(obj):
    assert obj["method"] in {"initialize", "initialized", "skills/list"}
    requests.append(obj["method"])
    proc.stdin.write(json.dumps(obj, separators=(",", ":")).encode() + b"\n")
    proc.stdin.flush()

def response(i):
    global stderr_bytes, notifications
    while time.monotonic() < deadline:
        while b"\n" in buf:
            line, _, remain = buf.partition(b"\n")
            buf[:] = remain
            if not line.strip():
                continue
            obj = json.loads(line)
            if obj.get("id") == i and ("result" in obj or "error" in obj):
                if "error" in obj:
                    raise RuntimeError(f"native method {i} returned error code {obj['error'].get('code')}")
                return obj["result"]
            # Never execute server-initiated requests. Ignore metadata-only notifications.
            if "id" in obj and "method" in obj:
                raise RuntimeError("unexpected app-server request; stopping without response")
            notifications += 1
        for key, _ in sel.select(max(0.0, min(0.5, deadline-time.monotonic()))):
            data = os.read(key.fileobj.fileno(), 65536)
            if not data:
                sel.unregister(key.fileobj)
                if key.data == "stdout":
                    raise RuntimeError("app-server stdout closed before requested response")
            elif key.data == "stderr":
                # Keep only aggregate bytes, no private/system metadata or raw diagnostic text.
                stderr_bytes += len(data)
            else:
                buf.extend(data)
                if len(buf) > 2*1024*1024:
                    raise RuntimeError("native response over 2 MiB limit")
    raise RuntimeError("bounded native discovery timeout")

try:
    send({"id": 1, "method": "initialize", "params": {
        "clientInfo": {"name": "agenttools-portability-audit", "version": "1.0"},
        "capabilities": {"experimentalApi": True, "explicitGatewayOauth": True}}})
    response(1)
    send({"method": "initialized", "params": {}})
    send({"id": 2, "method": "skills/list",
          "params": {"cwds": [str(project)], "forceReload": True}})
    data=response(2)["data"]
    assert len(data)==1 and data[0]["cwd"]==str(project), "unexpected native discovery root"
    entry=data[0]
    receipt["nativeErrors"] = len(entry["errors"])
    assert not entry["errors"], "native discovery reported errors"
    for row in entry["skills"]:
        scope = row["scope"]
        p = Path(row["path"])
        if scope != "repo":
            # Count only; do not retain names, paths, descriptions, interfaces or dependencies.
            receipt["nonProjectScopeCounts"][scope] = receipt["nonProjectScopeCounts"].get(scope, 0)+1
            continue
        assert p.is_absolute() and p.resolve().is_relative_to(project), "repo-scoped skill outside fixture"
        rel = p.resolve().relative_to(project).as_posix()
        name=row["name"]
        ref=expected.get(name) or legacy.get(name)
        assert ref and ref["path"]==rel, "unexpected native project entry"
        d=p.read_bytes()
        blob=hashlib.sha1(f"blob {len(d)}\0".encode()+d).hexdigest()
        assert blob==ref["sha"], "native path hash mismatch"
        row_receipt={"name":name,"path":rel,"scope":scope,"enabled":row["enabled"],"blobSha":blob}
        receipt["projectRoster" if name in expected else "legacyRoster"].append(row_receipt)
    receipt["projectRoster"].sort(key=lambda x:x["name"])
    receipt["legacyRoster"].sort(key=lambda x:x["name"])
    assert len(receipt["projectRoster"])==len(expected)
    assert {r["name"] for r in receipt["projectRoster"]}==set(expected)
    assert all(r["enabled"] for r in receipt["projectRoster"])
    receipt["result"]="pass"
except Exception as e:
    receipt["result"]="fail"
    receipt["failureClass"]=type(e).__name__
    # Known synthetic failure message only; unexpected exception includes no raw private text.
    receipt["failureSummary"]=str(e) if isinstance(e,(AssertionError,RuntimeError)) else "unexpected protocol/schema result"
finally:
    proc.stdin.close()
    try:
        proc.wait(timeout=5)
        receipt["naturalExit"]=True
    except subprocess.TimeoutExpired:
        proc.terminate()
        try:
            proc.wait(timeout=3)
        except subprocess.TimeoutExpired:
            # Own process group only; no unrelated process signals.
            os.killpg(proc.pid,9)
            proc.wait(timeout=3)
        receipt["naturalExit"]=False
    receipt["exitCode"]=proc.returncode
    receipt["stderrBytesConsumed"]=stderr_bytes
    receipt["notificationsIgnored"]=notifications
    for row in public:
        source=project / row["path"]
        blob=source.read_bytes()
        assert hashlib.sha1(f"blob {len(blob)}\0".encode()+blob).hexdigest()==row["sha"]
    assert {x.relative_to(project).as_posix() for x in project.rglob("*")
            if x.is_file() and ".git" not in x.relative_to(project).parts}=={r["path"] for r in public}
    receipt["publicFixtureUnchanged"]=True
    with a.receipt.open("x",encoding="utf-8") as stream:
        stream.write(json.dumps(receipt,indent=2,sort_keys=True)+"\n")
    print(json.dumps({k:v for k,v in receipt.items() if k not in ("projectRoster","legacyRoster")},sort_keys=True))
    print("Canonical:",len(receipt["projectRoster"]),"legacy:",len(receipt["legacyRoster"]))
    raise SystemExit(0 if receipt["result"]=="pass" and receipt["naturalExit"] and receipt["exitCode"]==0 else 1)
