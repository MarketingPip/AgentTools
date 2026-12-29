"""Retrieval and behavior tests. Does not call a model or a remote service."""
import json
import os
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
SK = ROOT/".agents/skills"
LAB = SK/"decision-lab"
sys.path[:0] = [str(LAB/"scripts"),str(SK/"skill-discovery/scripts")]
import decide
import find

CASES = {
    "remotion subtitles":"remotion-captions", "a4 pdf":"document-export",
    "user research":"user-research", "support ticket triage":"ticket-triage",
    "campaign plan":"campaign-plan", "seo audit":"seo-audit",
    "systematic debugging":"systematic-debugging", "write word document":"docx",
    "email sequence":"email-sequence", "meeting intelligence":"notion-meeting-intelligence",
    "editable Excel PowerPoint":"table-to-office", "offline html table graph":"web-table-chart",
    "sales call prep":"call-prep", "figma implement design":"figma-implement-design",
    "bowling game":"game-studio-qa", "tradeoffs":"decision-lab",
    "dossier video":"dossier-video", "research dossier":"source-research-workflow",
    "browser keyboard journey":"browser-user-journeys", "Jupyter notebook":"jupyter-notebook"
}


class Search(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = list(find.candidates())

    def test_named_requests(self):
        top = 0
        for query, expected in CASES.items():
            with self.subTest(query=query):
                result = [x["name"] for x in find.rank(query,self.rows,3)]
                self.assertIn(expected,result)
                top += result[0] == expected
        print("Development queries",len(CASES),"top 1",top)

    def test_format(self):
        self.assertNotIn("document-export",[x["name"] for x in find.rank("word document",self.rows)])
        self.assertEqual([],find.rank("zznomatchzz",self.rows))

    def test_cache_fallback(self):
        r = subprocess.run([sys.executable,"-I","-S",find.__file__,"ticket triage","--skills-sh"],
                           env={k:v for k,v in os.environ.items() if k!="VERCEL_OIDC_TOKEN"},
                           capture_output=True,text=True)
        self.assertEqual(r.returncode,2)
        self.assertEqual(json.loads(r.stdout)["candidates"][0]["name"],"ticket-triage")

    def test_live_contract(self):
        fixture = {"data":[{"source":"expo/skills","slug":"react-native","installUrl":"untrusted"},
                            {"source":"../x","slug":"bad"}]}
        with patch.dict(os.environ,VERCEL_OIDC_TOKEN="synthetic"), patch.object(find,"request",return_value=fixture) as call:
            items = find.skills_sh("react native",5)
            self.assertEqual([i["url"] for i in items],["https://skills.sh/expo/skills/react-native"])
            self.assertTrue(call.call_args.args[0].startswith("https://skills.sh/api/v1/skills/search?"))
            with self.assertRaises(ValueError):
                find.skills_sh("private@example.org",5)

    def test_refresh(self):
        row = {"type":"blob","path":"skills/demo/SKILL.md"}
        commit_sha, tree_sha = "a"*40, "b"*40
        head = {"sha":commit_sha,"commit":{"tree":{"sha":tree_sha}}}
        fixture = {"tree":[row],"sha":tree_sha,"truncated":False}
        api = "https://api.github.com/repos/openai/skills"
        responses = {api+"/commits/HEAD":head,api+"/git/trees/"+tree_sha+"?recursive=1":fixture}
        with patch.object(find,"request",side_effect=responses.__getitem__):
            item = find.refresh("openai/skills")[0]
            self.assertEqual(item["name"],"demo")
            self.assertEqual(item["pin"],commit_sha)
            fixture["truncated"] = True
            with self.assertRaises(ValueError):
                find.refresh("openai/skills")
            with self.assertRaises(ValueError):
                find.refresh("../escape")

    def test_pins(self):
        for repo, item in json.loads(find.INDEX.read_text()).items():
            self.assertTrue(item["paths"])
            self.assertEqual(len(item["paths"]),len(set(item["paths"])))
        for path in ["../SKILL.md","a/../../SKILL.md","x?z/SKILL.md","/SKILL.md"]:
            with self.assertRaises(ValueError):
                list(find.upstream("example/repo","b"*40,[path]))

    def test_exact_name_coverage(self):
        names = {r["name"] for r in self.rows if r["source"]!="local"}
        engine = find.Search(self.rows)
        hits = sum(any(r["name"]==n for r in engine.rank(n,5)) for n in names)
        print("Exact folder name in top 5",hits,"of",len(names))
        self.assertEqual(hits,len(names))


class Decision(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads((LAB/"assets/plans.json").read_text())

    def test_crossover(self):
        self.assertEqual(decide.assess(self.plan)["choices"],["cached_renderer"])
        u = self.plan["options"]["cached_renderer"]["utility"]
        u["short_deadline"] = .6
        self.assertEqual(len(decide.assess(self.plan)["choices"]),2)
        u["short_deadline"] = .5
        self.assertEqual(decide.assess(self.plan)["choices"],["stdlib"])

    def test_block(self):
        self.plan["required"].append("approved")
        self.assertEqual(decide.assess(self.plan)["status"],"blocked")

    def test_update(self):
        case = json.loads((LAB/"assets/update.json").read_text())
        self.assertAlmostEqual(decide.assess(case)["posterior"],8/26)
        for bad in (float("nan"),2,True,"0.5"):
            with self.assertRaises(ValueError):
                decide.assess(dict(case,prior=bad))
        with self.assertRaises(ValueError):
            decide.assess(dict(case,p_e_if_h=0,p_e_if_not_h=0))


if __name__=="__main__":
    unittest.main()
