#!/usr/bin/env python3
"""Safely extract a verified AOSP archive, preserving zero-filled sparse regions."""
import os, sys, tempfile, zipfile
from pathlib import Path
archive, dest = Path(sys.argv[1]), Path(sys.argv[2]).resolve()
dest.mkdir(parents=True, exist_ok=True)
with zipfile.ZipFile(archive) as z:
    for member in z.infolist():
        path=(dest/member.filename).resolve()
        if not path.is_relative_to(dest):
            raise ValueError("ZIP path outside destination")
        if member.is_dir():
            path.mkdir(parents=True,exist_ok=True)
            continue
        path.parent.mkdir(parents=True,exist_ok=True)
        if path.exists():
            if path.stat().st_size != member.file_size:
                raise RuntimeError(f"Existing file has the wrong size: {path.name}")
            continue
        fd,p=tempfile.mkstemp(dir=path.parent,prefix=".image-install-")
        temporary=Path(p)
        try:
            zero=bytes(1024*1024)
            with z.open(member) as src, os.fdopen(fd,"wb") as out:
                while block:=src.read(len(zero)):
                    if block==zero[:len(block)]:
                        out.seek(len(block),os.SEEK_CUR)
                    else:
                        out.write(block)
                out.truncate()
            os.link(temporary,path)
        finally:
            temporary.unlink(missing_ok=True)
