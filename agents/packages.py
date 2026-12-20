"""Inspect user-provided archives and stage one verified package. No installation hooks."""
import argparse
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import re
import stat
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
SOURCES = {
    "build": ("EDrdG7LnuLR5qd7I-grok-workspace.zip",".grok/skills/",
              "40d33a6d02b1acd217e82fe084d82e1edfc0ae985b691e3c246164eae2a6a219"),
    "design": ("skills.zip","skills/",
               "b504bbf05563cec73e16240659e03a93d6779e9a613a9a5c34b99a11d3594360"),
}


def load(source):
    name, prefix, pin = SOURCES[source]
    path = ROOT/name
    if path.is_symlink() or path.stat().st_size > 1000000:
        raise ValueError("invalid archive")
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != pin:
        raise ValueError("review changed archive and update pin")
    packages = {}
    with ZipFile(io.BytesIO(raw)) as z:
        if sum(i.file_size for i in z.infolist()) > 4000000:
            raise ValueError("expanded size exceeds budget")
        for info in z.infolist():
            if not info.filename.startswith(prefix) or info.is_dir():
                continue
            parts = info.filename[len(prefix):].split("/")
            if len(parts)<2 or any(not re.fullmatch("[a-zA-Z0-9_.-]+",s) or s in (".","..") for s in parts):
                raise ValueError("unsafe member")
            if stat.S_IFMT(info.external_attr >> 16) not in (0,stat.S_IFREG):
                raise ValueError("non-regular file")
            dest = "/".join(parts[1:])
            bucket = packages.setdefault(parts[0],{})
            if dest.casefold() in {k.casefold() for k in bucket}:
                raise ValueError("duplicate path")
            bucket[dest] = z.read(info)
    for slug, files in packages.items():
        if not re.search(r"(?m)^name: "+re.escape(slug)+r"$",files["SKILL.md"].decode()):
            raise ValueError("unexpected metadata")
    return packages


def catalog():
    for src in SOURCES:
        for name,files in sorted(load(src).items()):
            yield {"id":src+"/"+name,"files":len(files),
                   "bytes":sum(map(len,files.values())),
                   "scripts":[p for p in sorted(files) if PurePosixPath(p).suffix in (".js",".cjs",".py")]}


def stage(identifier, parent, budget, review=False):
    src,slug = identifier.split("/",1)
    files = load(src)[slug]
    if not review:
        return files["SKILL.md"].decode()
    if sum(map(len,files.values())) > budget:
        raise ValueError("insufficient payload allowance")
    parent = Path(parent)
    if not parent.is_dir() or parent.resolve()!=parent.absolute():
        raise ValueError("use an existing trusted directory without symlinks")
    dest = parent/slug
    # Exclusive creation guarantees an existing user package is never replaced.
    dest.mkdir(mode=0o700)
    made = []
    try:
        for key,raw in sorted(files.items(),key=lambda pair:pair[0]=="SKILL.md"):
            p = dest/key
            p.parent.mkdir(parents=True,exist_ok=True)
            with p.open("xb") as f:
                made.append(p)
                f.write(raw)
            if p.read_bytes()!=raw:
                raise ValueError("readback mismatch")
    except Exception:
        for p in made:
            p.unlink(missing_ok=True)
        raise
    return json.dumps({"package":identifier,"verified_files":len(files),"hooks_run":False})


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("package",nargs="?",help="e.g. design/better-writing")
    ap.add_argument("--stage",type=Path,help="existing trusted project directory for one reviewed package")
    ap.add_argument("--max-bytes",type=int,default=500000)
    args=ap.parse_args()
    if args.stage and not args.package:
        ap.error("choose one package")
    try:
        print(stage(args.package,args.stage,args.max_bytes,args.stage is not None) if args.package
              else json.dumps(list(catalog()),indent=2))
    except (OSError,ValueError,KeyError) as exc:
        ap.error(str(exc))
