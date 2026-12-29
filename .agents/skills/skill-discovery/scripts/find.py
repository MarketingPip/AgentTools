"""Search a project and pinned public file names offline. Never install or invoke candidates."""
import argparse
import json
from functools import lru_cache
import os
import math
from collections import Counter
from pathlib import Path
import re
import sys
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import build_opener, HTTPRedirectHandler, Request

HOME = Path(__file__).resolve().parents[1]
INDEX = HOME / "assets/sources.json"
SEG = r"[a-zA-Z0-9_.-]+"
STOP = set("a an the to for of in use my please me make build with on this and i need from get create using find skill skills".split())
ALIASES = {
    "excel":"xlsx", "spreadsheet":"xlsx", "powerpoint":"pptx", "slides":"pptx",
    "word":"docx", "subtitles":"captions", "subtitling":"captions", "transcription":"transcribe",
    "charts":"chart", "graph":"chart", "plot":"chart", "scrape":"extract",
    "tests":"test", "testing":"test", "debug":"debugging", "bug":"debugging",
    "emails":"email", "campaigns":"campaign", "movies":"video", "film":"video",
    "tickets":"ticket", "workbook":"xlsx", "deck":"pptx", "meetings":"meeting",
}
LOCAL = {
    "web-table-chart":"html table csv chart svg offline extract",
    "table-to-office":"xlsx pptx editable office chart csv",
    "document-export":"pdf markdown a4 export",
    "dossier-video":"dossier video narrated mp4",
    "decision-lab":"compare tradeoffs bayesian uncertainty sensitivity",
    "spec-driven-tdd":"gherkin regression test tdd",
    "game-studio-qa":"bowling three game playable",
    "source-research-workflow":"evidence dossier research",
    "browser-user-journeys":"keyboard browser user journey",
    "bounded-task-loop":"ralph retry loop",
}


@lru_cache(maxsize=4096)
def terms(text):
    keys = set()
    for word in re.findall("[a-z0-9]+",text.lower()):
        if word in STOP:
            continue
        if word in ALIASES:
            word = ALIASES[word]
        elif word.endswith("s") and len(word)>4 and not word.endswith(("ss","us","is")):
            word = word[:-1]
        keys.add(word)
    return frozenset(keys)


def valid_path(value):
    return (isinstance(value,str) and len(value)<=512 and
            all(re.fullmatch(SEG,s) and s not in (".","..") for s in value.split("/")))


def upstream(repo, sha, paths):
    if not valid_path(repo) or repo.count("/") != 1 or not re.fullmatch("[0-9a-f]{40}",sha):
        raise ValueError("invalid repository or pin")
    for path in paths:
        if not valid_path(path) or not (path == "SKILL.md" or path.endswith("/SKILL.md")):
            raise ValueError("invalid path")
        name = repo.split("/")[-1] if path == "SKILL.md" else path.split("/")[-2]
        row = dict(name=name, source=repo, path=path,
                   url=f"https://github.com/{repo}/blob/{sha}/{path}", pin=sha)
        if path == "SKILL.md":
            row["name_basis"] = "repository-slug"
        yield row


def candidates(index=INDEX, root=HOME.parent):
    for md in sorted(root.glob("*/SKILL.md")):
        if md.is_file() and md.resolve()==md and valid_path(md.parent.name):
            yield dict(name=md.parent.name, source="local", path=md.parent.name+"/SKILL.md")
    for repo, meta in json.loads(index.read_text(encoding="utf8")).items():
        yield from upstream(repo,meta["sha"],meta["paths"])


def features(row):
    local = row["source"]=="local"
    name = row["name"]
    words = terms(name)
    tags = terms(LOCAL.get(name,"")) if local else terms(
        "" if row["path"] == "SKILL.md" else row["path"].rsplit("/",2)[0])
    if not local:
        tags |= terms(row["source"].split("/")[0])
    return words, tags


class Search:
    """IDF favors uncommon words. Discount publisher and directory hints."""
    def __init__(self, rows):
        self.rows = list(rows)
        self.features = [features(row) for row in self.rows]
        freq = Counter(term for words,tags in self.features for term in words|tags)
        self.idf = {t:1+math.log((len(self.rows)+1)/(n+1)) for t,n in freq.items()}

    def rank(self, query, limit=5):
        q = terms(query)
        scored = []
        formats = q & {"pdf","mp4","docx","xlsx","pptx","svg"}
        for row,(words,tags) in zip(self.rows,self.features):
            local = row["source"]=="local"
            name = row["name"]
            if query.strip().lower() == name.lower():
                scored.append(dict(row,score=1000+int(local),matched=[name]))
                continue
            matched = q & (words|tags)
            if not matched or not formats.issubset(words|tags):
                continue
            if not local and not q & words and len(matched)<2:
                continue
            relevance = sum(self.idf[t]*(1 if t in words else .85 if local else .42)
                            for t in sorted(matched))
            score = relevance/(1+.09*len(words-q)) + 2*(words==q)+1.2*local
            scored.append(dict(row,score=round(score,3),matched=sorted(matched)))
        return sorted(scored,key=lambda r:(-r["score"],r["name"],r["source"],r["path"]))[:limit]


def rank(query, rows, limit=5):
    return Search(rows).rank(query,limit)


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs):
        return None


def request(url, token=None):
    headers = {"Accept":"application/json","User-Agent":"AgentTools-discovery"}
    if token:
        headers["Authorization"]="Bearer "+token
    with build_opener(NoRedirect()).open(Request(url,headers=headers),timeout=10) as response:
        raw = response.read(8_000_001)
    if len(raw)>8_000_000:
        raise ValueError("oversized response")
    return json.loads(raw)


def skills_sh(query, limit):
    token = os.getenv("VERCEL_OIDC_TOKEN")
    if not token:
        raise ValueError("No Vercel OIDC token. Use the public directory manually.")
    if not re.fullmatch(r"[A-Za-z0-9 +.#-]{2,80}",query):
        raise ValueError("Use short public search terms")
    doc = request("https://skills.sh/api/v1/skills/search?"+urlencode({"q":query,"limit":limit}),token)
    if not isinstance(doc["data"],list):
        raise ValueError("unexpected response")
    results = []
    for item in doc["data"][:limit]:
        repo, slug = item["source"],item["slug"]
        if valid_path(repo) and repo.count("/")==1 and valid_path(slug) and "/" not in slug:
            results.append(dict(source=repo,name=slug,url=f"https://skills.sh/{repo}/{slug}",pin=None))
    return results


def refresh(repo):
    if not valid_path(repo) or repo.count("/") != 1:
        raise ValueError("use owner/repository")
    # GitHub returns distinct commit and tree object IDs. Only a commit
    # pins a blob URL; read its exact tree to avoid a moving HEAD.
    api = "https://api.github.com/repos/" + repo
    head = request(api + "/commits/HEAD")
    commit_sha = head["sha"]
    tree_sha = head["commit"]["tree"]["sha"]
    if not all(isinstance(sha, str) and re.fullmatch("[0-9a-f]{40}", sha)
               for sha in (commit_sha, tree_sha)):
        raise ValueError("invalid HEAD commit or tree pin")
    tree = request(api + "/git/trees/" + tree_sha + "?recursive=1")
    if tree["sha"] != tree_sha:
        raise ValueError("tree pin mismatch")
    if tree["truncated"] is not False:
        raise ValueError("incomplete tree")
    paths = [item["path"] for item in tree["tree"]
             if item["type"]=="blob" and (item["path"] == "SKILL.md" or item["path"].endswith("/SKILL.md"))]
    if not paths:
        raise ValueError("empty tree")
    return list(upstream(repo,commit_sha,paths))


def directory(query,limit):
    snapshot = json.loads((HOME/"assets/openclaw.json").read_text())
    matches = []
    for path in snapshot["categories"]:
        name = Path(path).stem
        overlap = terms(query) & terms(name)
        if overlap and valid_path(path):
            matches.append(dict(category=name,matched=sorted(overlap),
                                url="https://github.com/{}/blob/{}/{}".format(
                                    snapshot["repo"],snapshot["sha"],path)))
    return sorted(matches,key=lambda r:(-len(r["matched"]),r["category"]))[:limit]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("query")
    p.add_argument("--limit",type=int,choices=range(1,21),default=5)
    p.add_argument("--index",type=Path,default=INDEX)
    p.add_argument("--skills-sh",action="store_true",help="send only public search terms to skills.sh")
    p.add_argument("--github",metavar="OWNER/REPO",help="check one upstream tree live")
    p.add_argument("--openclaw",action="store_true",help="list matching offline VoltAgent categories")
    p.add_argument("--archives",action="store_true",help="include supplied packages in a full checkout")
    args = p.parse_args()
    if args.openclaw:
        matches = directory(args.query,args.limit)
        print(json.dumps(dict(directories=matches,review="Category links only. Review each publisher and package."), indent=2))
        return int(not matches)
    rows = list(candidates(args.index))
    errors, live = {}, {}
    if args.archives:
        catalog = HOME.parents[2]/"agents/packages.json"
        if not catalog.is_file():
            p.error("archive search needs the full AgentTools checkout")
        for entry in json.loads(catalog.read_text(encoding="utf8")):
            key = entry["id"]
            if not re.fullmatch(r"(?:build|design)/[a-z0-9-]+",key):
                p.error("unexpected package ID")
            src, slug = key.split("/")
            rows.append(dict(name=slug,source="archive/"+src,path=key+"/SKILL.md",
                             inspect="python3 -I -S agents/packages.py "+key))
    if args.github:
        try:
            fresh = refresh(args.github)
            rows = [r for r in rows if r["source"]!=args.github]+fresh
            live["github"] = len(fresh)
        except (OSError,ValueError,TypeError,KeyError,AttributeError) as e:
            errors["github"] = str(e.code) if isinstance(e,HTTPError) else type(e).__name__
    if args.skills_sh:
        try:
            live["skills.sh"] = skills_sh(args.query,args.limit)
        except (OSError,ValueError,TypeError,KeyError,AttributeError) as e:
            errors["skills.sh"] = str(e.code) if isinstance(e,HTTPError) else (
                "missing VERCEL_OIDC_TOKEN" if not os.getenv("VERCEL_OIDC_TOKEN") else type(e).__name__)
    results = rank(args.query,rows,args.limit)
    print(json.dumps(dict(candidates=results,live=live,errors=errors,
                          review="Match by name only. Inspect scope, license, scripts and dependencies. No installation."),
                     indent=2))
    return 2 if errors else int(not results and not live.get("skills.sh"))


if __name__ == "__main__":
    sys.exit(main())
