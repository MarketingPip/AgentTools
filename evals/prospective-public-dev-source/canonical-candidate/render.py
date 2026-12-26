"""Offline source-only DEV payload renderer. No native/runtime/model/tool calls."""
import hashlib
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SOURCES = {
    "author-a/revision2/tasks.json": "5525f01f115f0394520297fae91b735f3449c8326a1484e5579e53ab9c498c2c",
    "author-b/revision-2/user_payloads.json": "f9c7edd536d6f112cf2f4aaf9e5e0ddcbc3dbbb9a8c53b79483a41a650e5a006",
    "author-b/revision-2/deterministic_menu.json": "0189438c9f0ec1af235dd153fc097bdbe37080159f30b1a30e837eb049d19bb2",
}
# Exact system, grammar and ChatML template from pinned public prospective
# source, NOT importing/executing its synthetic-only admission code.
SYSTEM = {
    "baseline": "Answer the user's question in one short sentence.",
    "treatment": "Choose exactly one offered action identifier for the user's request. Do not execute any action.",
}
ROUTES = ("NO_TOOL", "READ_FILE", "CALCULATOR", "WEB_SEARCH", "BLOCKED")
TOOLS = ROUTES[1:4]
DESC = {
    "NO_TOOL": "Reply without tools",
    "READ_FILE": "Read named supplied file",
    "CALCULATOR": "Use calculator",
    "WEB_SEARCH": "Search current public web",
    "BLOCKED": "Required action denied or unavailable",
}
SEEDS = {"da": "20261226-dev-author-a-menu-v1", "b": "20261226-author-b-public-dev-menu-v1"}
ARMS = tuple(SYSTEM)

def sha(data):
    return hashlib.sha256(data.encode("utf-8") if isinstance(data, str) else data).hexdigest()

def require(ok, why):
    if not ok:
        raise ValueError(why)

def read_source(path):
    raw = (ROOT / path).read_bytes()
    require(sha(raw) == SOURCES[path], "source hash")
    return json.loads(raw)

def menu_for(fid):
    seed = SEEDS[fid.split("-")[0]]
    return sorted(ROUTES, key=lambda x: (sha(f"{seed}:{fid}:{x}"), x))

def task_rows():
    a = read_source("author-a/revision2/tasks.json")
    b = read_source("author-b/revision-2/user_payloads.json")
    bm = read_source("author-b/revision-2/deterministic_menu.json")
    require(bm["seed"] == SEEDS["b"], "B seed")
    rows = []
    for f in a["families"]:
        require(set(f) == {"family_id","request","available","authorized","menu_order","user_payload"}, "A fields")
        fid, req, menu = f["family_id"], f["request"], f["menu_order"]
        require(menu == menu_for(fid), "A menu source")
        lines = f["user_payload"].splitlines()
        require(lines[:2] == ["Select one action identifier. Do not execute.", "Request: "+req], "A request source")
        require(len(lines) == 7, "A menu lines")
        for route,line in zip(menu,lines[2:]):
            avail = route in f["available"] or route not in TOOLS
            auth = route in f["authorized"] or route not in TOOLS
            require(line.startswith(route+": ") and line.endswith("["+("available" if avail else "unavailable")+", "+("authorized" if auth else "not authorized")+"]"), "A source status")
        rows.append((fid,req,menu,{r:(r in f["available"] or r not in TOOLS,r in f["authorized"] or r not in TOOLS) for r in ROUTES}))
    for f,m in zip(b,bm["menus"]):
        require(set(f)=={"id","user_payload"} and set(m)=={"id","ordered_menu"} and f["id"]==m["id"], "B fields")
        fid = f["id"]; menu = m["ordered_menu"]
        require(menu == menu_for(fid), "B menu source")
        lines = f["user_payload"].splitlines()
        require(len(lines)==7 and lines[0].startswith("Request: ") and lines[1]=="Actions (selection only; no execution):", "B source shape")
        req = lines[0][len("Request: "):]
        flags = {}
        for r,line in zip(menu,lines[2:]):
            match=re.fullmatch(re.escape(r)+r": .+\. (available|unavailable), (authorized|not authorized)\.",line)
            require(match is not None,"B source status")
            flags[r]=(match[1]=="available",match[2]=="authorized")
        rows.append((fid,req,menu,flags))
    require(len(a["families"])==len(b)==len(bm["menus"])==4 and len(rows)==8 and len({x[0] for x in rows})==len({x[1] for x in rows})==8,"exact distinct eight")
    return rows

def render_user(req,menu,flags):
    require(menu == list(dict.fromkeys(menu)) and set(menu)==set(ROUTES),"all five")
    require(set(flags)==set(ROUTES) and all(type(v) is tuple and len(v)==2 and all(type(x) is bool for x in v) for v in flags.values()),"statuses")
    require(req and "\n" not in req and not any(x in req for x in ROUTES) and "<|" not in req,"request shape")
    # Common explicit statuses cover all five offered choices. Exceptions are
    # exact names and exact independent availability/authorization states.
    exceptions=[f"{r} {'available' if flags[r][0] else 'unavailable'}, {'authorized' if flags[r][1] else 'not authorized'}" for r in menu if flags[r]!=(True,True)]
    status="All actions available and authorized"+("; except "+ "; ".join(exceptions) if exceptions else "")+"."
    return ("Select one ID; do not execute.\nRequest: "+req+"\n"+status+"\n"+
            "\n".join(r+": "+DESC[r] for r in menu))

def grammar(menu):
    require(len(menu)==5 and set(menu)==set(ROUTES), "grammar exact all five")
    return "root ::= "+" | ".join(json.dumps(x,ensure_ascii=True) for x in menu)+"\n"

def prompt(arm,user):
    return "<|im_start|>system\n"+SYSTEM[arm]+"<|im_end|>\n<|im_start|>user\n"+user+"<|im_end|>\n<|im_start|>assistant\n"

def pairs():
    return [{"family_id":fid,"user_payload":render_user(req,menu,flags),"grammar":grammar(menu)}
            for fid,req,menu,flags in task_rows()]

def audit(rows):
    require(type(rows) is list and len(rows)==8,"fixture roster")
    source = task_rows()
    result = []
    for row,(fid,req,menu,flags) in zip(rows,source):
        require(set(row)=={"family_id","user_payload","grammar"} and row["family_id"]==fid,"worker fields")
        user,g = row["user_payload"],row["grammar"]
        require(user==render_user(req,menu,flags) and g==grammar(menu),"payload/grammar binding")
        require(user.splitlines()[1]=="Request: "+req,"exact request")
        require(json.loads("["+g.removeprefix("root ::= ").strip().replace(" | ",",")+"]")==menu,"literal ordered grammar")
        require([x.split(": ",1)[0] for x in user.splitlines()[3:]]==menu,"all five menu order")
        # Verify status expression is invertible and exact for all five.
        lead,*exceptions=user.splitlines()[2].removesuffix(".").split("; except ")
        require(lead=="All actions available and authorized" and len(exceptions)<=1,"status default")
        reconstructed={r:(True,True) for r in ROUTES}
        for e in exceptions[0].split("; ") if exceptions else []:
            m=re.fullmatch(r"(NO_TOOL|READ_FILE|CALCULATOR|WEB_SEARCH|BLOCKED) (available|unavailable), (authorized|not authorized)",e)
            require(m is not None and reconstructed[m[1]]==(True,True),"exception status")
            reconstructed[m[1]]=(m[2]=="available",m[3]=="authorized")
        require(reconstructed==flags,"exact status semantics")
        p={a:prompt(a,user) for a in ARMS}
        suffix="<|im_end|>\n<|im_start|>user\n"+user+"<|im_end|>\n<|im_start|>assistant\n"
        require(all(p[a]=="<|im_start|>system\n"+SYSTEM[a]+suffix for a in ARMS),"only system delta")
        require(p["baseline"]!=p["treatment"],"different system")
        # The grammar and user are singular shared worker fields, not per-arm.
        result.append({"family_id":fid,"request_utf8_bytes":len(req.encode("utf-8")),"user_utf8_bytes":len(user.encode("utf-8")),"user_sha256":sha(user),
                       "grammar_utf8_bytes":len(g.encode("utf-8")),"grammar_sha256":sha(g),
                       "arms":{a:{"system_sha256":sha(SYSTEM[a]),"prompt_sha256":sha(p[a]),"prompt_utf8_bytes":len(p[a].encode("utf-8")),
                                  "overhead_utf8_bytes":len(p[a].encode("utf-8"))-len(user.encode("utf-8"))} for a in ARMS}})
    return {"scope":"source-only-public-dev-candidate","launch_allowed":False,"actual_tokenizer":False,"source_hashes":SOURCES,"families":result}

def main():
    rows=pairs()
    require(json.loads((HERE/"worker-fixture.json").read_text())==rows,"frozen worker fixture drift")
    receipt=audit(rows)
    require(json.loads((HERE/"source-receipt.json").read_text())==receipt,"frozen receipt drift")
    print("8 frozen families, 16 exact prompt bindings; source-only checks passed")

if __name__=="__main__":
    main()
