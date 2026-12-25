#!/usr/bin/env python3
"""Deterministic, no-network package/relative-Markdown-link inventory.

This inventories declared Markdown links, not dynamic code, shell imports,
model behavior, native discovery, dependency installation or runtime closure.
Only exact tracked source Markdown is read. No skills are executed.
"""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
from urllib.parse import unquote, urlsplit

NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
SHA = re.compile(r"[0-9a-f]{40}\Z")
ROOTS = {".agents/skills": "canonical", "skills": "legacy-reference"}
INLINE = re.compile(r"\]\(\s*(?:<([^>\n]+)>|([^\s)]+))")
REFERENCE = re.compile(r"(?m)^ {0,3}\[[^\]\n]+\]:\s*(?:<([^>\n]+)>|([^\s]+))")


class ManifestError(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise ManifestError(message)


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")


def blob_sha(data):
    return hashlib.sha1(f"blob {len(data)}\0".encode("ascii") + data).hexdigest()


def path_parts(path):
    require(isinstance(path, str) and bool(path) and not path.startswith("/") and "\\" not in path
            and "\x00" not in path, f"unsafe tracked path: {path!r}")
    parts = path.split("/")
    require(all(p and p not in {".", ".."} for p in parts), f"unsafe tracked path: {path!r}")
    return parts


class Tree:
    def __init__(self, entries):
        self.entries = {}
        self.paths = set()
        self.folded = {}
        for raw in entries:
            require(isinstance(raw, dict) and set(("path", "mode", "type", "sha")) <= set(raw),
                    "malformed tree entry")
            p = raw["path"]
            parts = path_parts(p)
            require(p not in self.entries, f"duplicate tracked path: {p}")
            require(raw["type"] in {"blob", "tree", "commit"} and isinstance(raw["sha"], str)
                    and SHA.fullmatch(raw["sha"]) and isinstance(raw["mode"], str),
                    f"malformed tracked object: {p}")
            valid_modes = {"blob": {"100644", "100755", "120000"}, "tree": {"040000"}, "commit": {"160000"}}
            require(raw["mode"] in valid_modes[raw["type"]], f"invalid Git mode/type: {p}")
            self.entries[p] = {k: raw[k] for k in ("path", "mode", "type", "sha")}
            for i in range(1, len(parts) + 1):
                component = "/".join(parts[:i])
                self.paths.add(component)
                self.folded.setdefault(component.casefold(), set()).add(component)

    def check_path(self, path):
        parts = path_parts(path)
        for i in range(1, len(parts) + 1):
            component = "/".join(parts[:i])
            aliases = self.folded.get(component.casefold(), set())
            require(len(aliases) <= 1, f"ambiguous case-folded path: {component}: {sorted(aliases)}")
            require(component in self.paths, f"missing exact tracked path: {component}")
            entry = self.entries.get(component)
            if entry is not None:
                require(entry["mode"] != "120000" and entry["type"] != "commit",
                        f"symlink or submodule path is not portable: {component}")
                require(i == len(parts) or entry["type"] == "tree",
                        f"non-directory path component: {component}")
        return path

    def package_entries(self, package):
        prefix = package + "/"
        rows = sorted((e for p, e in self.entries.items()
                       if p.startswith(prefix) and e["type"] != "tree"), key=lambda e: e["path"])
        for e in rows:
            self.check_path(e["path"])
            require(e["type"] == "blob" and e["mode"] in {"100644", "100755"},
                    f"non-regular package member: {e['path']}")
        return rows


def git_tree(root, revision):
    require(isinstance(revision, str) and not revision.startswith("-"), "invalid git revision")
    raw = subprocess.check_output(["git", "ls-tree", "-r", "-t", "-z", revision], cwd=root)
    entries = []
    for row in raw.split(b"\0"):
        if not row:
            continue
        meta, p = row.split(b"\t", 1)
        mode, kind, sha = meta.decode("ascii").split()
        entries.append(dict(path=p.decode("utf-8", "strict"), mode=mode, type=kind, sha=sha))
    return entries


def read_exact(root, tree, path):
    tree.check_path(path)
    e = tree.entries.get(path)
    require(e is not None and e["type"] == "blob" and e["mode"] in {"100644", "100755"},
            f"Markdown not a tracked regular blob: {path}")
    q = root / path
    require(q.is_file() and q.resolve() == q and q.resolve().is_relative_to(root),
            f"missing/nonregular/escaping local Markdown: {path}")
    data = q.read_bytes()
    require(blob_sha(data) == e["sha"], f"Markdown Git hash mismatch: {path}")
    return data.decode("utf-8", "strict")


def markdown_links(text):
    # Ignore fenced and inline code examples; supported Markdown link forms
    # are inline links and reference definitions. Do not pretend to parse HTML,
    # code paths or shell syntax. Reference definitions are conservatively
    # counted even when not referenced by rendered prose.
    text = re.sub(r"(?ms)^ {0,3}(`{3,}|~{3,})[^\n]*\n.*?^ {0,3}\1[ \t]*(?:\n|$)", "", text)
    text = re.sub(r"(?<!`)`([^`\n]+)`(?!`)", "", text)
    for regex in (INLINE, REFERENCE):
        for match in regex.finditer(text):
            yield match.group(1) or match.group(2)


def resolve_link(source, raw, tree):
    require(not re.search(r"%(?![0-9A-Fa-f]{2})", raw), f"invalid percent-escaped link in {source}: {raw}")
    try:
        url = urlsplit(raw)
        target = unquote(url.path, errors="strict")
    except (ValueError, UnicodeError) as e:
        raise ManifestError(f"invalid link in {source}: {raw!r}") from e
    if url.scheme or url.netloc:
        # Absolute POSIX/Windows paths must not masquerade as URLs.
        require(url.scheme in {"http", "https", "mailto"} and not raw.startswith("//"),
                f"absolute/ambiguous dependency in {source}: {raw}")
        return None
    if not target and url.fragment and not url.query:
        return None
    require(bool(target) and not target.startswith("/") and "\\" not in target and "\x00" not in target
            and not url.query, f"unsafe relative link in {source}: {raw}")
    parts = list(PurePosixPath(source).parent.parts)
    for component in target.split("/"):
        if component in ("", "."):
            continue
        if component == "..":
            require(bool(parts), f"escaping relative link in {source}: {raw}")
            parts.pop()
        else:
            parts.append(component)
    require(bool(parts), f"relative link reaches repository root in {source}: {raw}")
    return tree.check_path("/".join(parts))


def manifest(root, entries):
    root = Path(root).resolve()
    tree = Tree(entries)
    packages = []
    relevant = []
    names = set()
    for container, kind in ROOTS.items():
        index_path = ".agents/README.md" if kind == "canonical" else "skills/README.md"
        index = read_exact(root, tree, index_path)
        relevant.append(tree.entries[index_path])
        leads = []
        for p in tree.entries:
            if not p.startswith(container + "/"):
                continue
            tail = p[len(container) + 1:].split("/")
            if len(tail) == 2 and tail[1] == "SKILL.md":
                leads.append((tail[0], p))
        require(bool(leads), f"empty skill container: {container}")
        prefix = "skills/" if kind == "canonical" else ""
        declared = re.findall(r"\]\(" + prefix + r"([a-z0-9-]+)/SKILL\.md\)", index)
        require(sorted(declared) == sorted(n for n, _ in leads), f"index roster mismatch: {container}")
        for name, entry in sorted(leads):
            require(NAME.fullmatch(name) and len(name) <= 64, f"invalid package name: {name}")
            require(name not in names, f"ambiguous canonical/legacy name: {name}")
            names.add(name)
            package = entry.rsplit("/", 1)[0]
            members = tree.package_entries(package)
            relevant.extend(members)
            body = read_exact(root, tree, entry)
            meta = body.split("---", 2)
            require(len(meta) == 3 and not meta[0].strip() and re.search(r"(?m)^name: " + re.escape(name) + r"$", meta[1])
                    and re.search(r"(?m)^description: .+", meta[1]), f"bad skill metadata: {entry}")
            link = ("skills/" if kind == "canonical" else "") + name + "/SKILL.md"
            require(index.count("](" + link + ")") == 1, f"index must list exactly once: {name}")
            local = []
            outside = []
            external = 0
            for e in members:
                source = e["path"]
                if not source.lower().endswith(".md"):
                    continue
                for raw in markdown_links(read_exact(root, tree, source)):
                    dest = resolve_link(source, raw, tree)
                    if dest is None:
                        external += 1
                        continue
                    record = {"source": source, "target": dest, "link": raw}
                    (local if dest == package or dest.startswith(package + "/") else outside).append(record)
            key = lambda row: (row["source"], row["target"], row["link"])
            outside_paths = sorted(set(e["target"] for e in outside))
            outside_objects = []
            for target in outside_paths:
                if target in tree.entries:
                    outside_objects.append(tree.entries[target])
                else:
                    # Explicit synthetic trees may omit directory objects.
                    children = sorted((e for p, e in tree.entries.items() if p.startswith(target + "/")), key=lambda e: e["path"])
                    outside_objects.append({"path": target, "type": "inferred-tree",
                                            "childrenFingerprint": hashlib.sha256(canonical(children)).hexdigest()})
            packages.append({"name": name, "kind": kind, "root": package,
                             "skillBlob": tree.entries[entry]["sha"],
                             "packaging": "legacy-reference-not-install-root" if kind != "canonical" else
                                          "full-checkout-required" if outside else "self-contained-link-candidate",
                             "detachedRuntime": "not-verified",
                             "members": [{**e, "path": e["path"][len(package) + 1:]} for e in members],
                             "insideLinks": sorted(local, key=key),
                             "outsideLinks": sorted(outside, key=key),
                             "outsidePaths": outside_paths,
                             "outsideObjects": outside_objects,
                             "externalOrAnchorLinkCount": external})
    packages.sort(key=lambda p: (p["kind"], p["name"]))
    return {"schema": "agenttools-skill-portability-v1",
            "scope": "Tracked Markdown links and package member Git objects; dynamic code/dependency/runtime closure not assessed.",
            "sourceFingerprint": hashlib.sha256(canonical(sorted(relevant, key=lambda e: e["path"]))).hexdigest(),
            "packages": packages}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    p.add_argument("--revision", default="HEAD")
    p.add_argument("--tree-json", type=Path, help="Exact explicit Git tree metadata for connector-backed offline review")
    p.add_argument("--check", type=Path, help="Compare exact generated manifest to existing file; no write")
    p.add_argument("--output", type=Path, help="Write a new manifest; refuse overwrite")
    a = p.parse_args()
    try:
        require(not (a.check and a.output), "choose --check or --output")
        if a.tree_json:
            snapshot = json.loads(a.tree_json.read_text())
            require(isinstance(snapshot, dict) and snapshot.get("truncated") is False
                    and isinstance(snapshot.get("tree"), list), "expected complete, untruncated tree snapshot")
            entries = snapshot["tree"]
        else:
            entries = git_tree(a.root, a.revision)
        receipt = json.dumps(manifest(a.root, entries), ensure_ascii=False, sort_keys=True, indent=2) + "\n"
        if a.check:
            require(a.check.read_bytes() == receipt.encode(), "manifest differs from source")
            print("PASS: manifest exact")
        elif a.output:
            with a.output.open("x", encoding="utf-8", newline="\n") as stream:
                stream.write(receipt)
        else:
            print(receipt, end="")
    except (ManifestError, OSError, UnicodeError, subprocess.CalledProcessError) as e:
        p.exit(1, f"FAIL: {e}\n")


if __name__ == "__main__":
    main()
