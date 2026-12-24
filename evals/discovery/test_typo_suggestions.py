"""Authored DEV only: offline deterministic named-typo companion controls."""
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
COMPANION = ROOT / "tools" / "skill-typo-discovery.py"
FINDER_PATH = ROOT / ".agents" / "skills" / "skill-discovery" / "scripts" / "find.py"
spec = importlib.util.spec_from_file_location("typo_companion", COMPANION)
companion = importlib.util.module_from_spec(spec)
spec.loader.exec_module(companion)
find = companion.find


def row(name, source="example-owner/example-skills", *, pin="a"*40):
    path = "skills/" + name + "/SKILL.md"
    return dict(name=name, source=source, path=path, pin=pin,
                url=f"https://github.com/{source}/blob/{pin}/{path}")


class NamedTypoDEV(unittest.TestCase):
    def test_osa_single_edit_and_bigram_bound(self):
        target = "cobalt"
        for q in ("cobalt", "coblt", "cobbal t".replace(" ", ""), "coblat", "cobelt"):
            with self.subTest(q=q):
                self.assertEqual(companion.osa_at_most_one(q, target), int(q != target))
                self.assertTrue(companion.bigrams(q) & companion.bigrams(target))
        for q in ("cob", "cobattx", "coraltz"):
            with self.subTest(q=q):
                self.assertIsNone(companion.osa_at_most_one(q, target))

    def test_generated_unique_opt_in_and_no_dispatch(self):
        item = row("cobalt-lantern")
        engine = companion.Search([item])
        q = "coblat lantrn"
        with patch.object(find, "request", side_effect=AssertionError("no network")):
            self.assertEqual(engine.rank(q), [])
            self.assertIsNone(engine._typos)
            out = engine.rank(q, enabled=True)
        self.assertEqual(len(out), 1)
        self.assertEqual({k: out[0][k] for k in item}, item)
        self.assertEqual(out[0]["match_mode"], "named-typo-suggestion")
        self.assertEqual(out[0]["query_tokens"], ["coblat", "lantrn"])
        self.assertEqual(out[0]["corrected_tokens"], ["cobalt", "lantern"])
        self.assertEqual(out[0]["edit_distances"], [1, 1])
        self.assertNotIn("score", out[0])
        self.assertIn("no installation", companion.response(out)["review"])

    def test_public_regression_named_query(self):
        # Previously exposed DEV target, not a new evaluation family.
        rows = list(find.candidates())
        engine = companion.Search(rows)
        q = "jupytar notebok"
        self.assertEqual(engine.baseline.rank(q), [])
        self.assertEqual(engine.rank(q), [])
        out = engine.rank(q, enabled=True)
        self.assertEqual([(r["source"], r["path"]) for r in out],
                         [("openai/skills", "skills/.curated/jupyter-notebook/SKILL.md")])
        self.assertEqual(out[0]["edit_distances"], [1, 1])

    def test_duplicate_and_competitor_ambiguity(self):
        a = row("cobalt-lantern")
        b = row("cobalt-lantern", "second-owner/skills")
        c = row("cobalt-lanters", "third-owner/skills")
        local = dict(name="cobalt-lantern",source="local",path="cobalt-lantern/SKILL.md")
        for rows,q in (
            ([a,b],"coblat lantrn"),
            ([a,a],"coblat lantrn"),
            ([a,c],"coblat lanterx"),
            ([a,local],"coblat lantrn"),
        ):
            with self.subTest(rows=rows,q=q):
                engine=companion.Search(rows)
                self.assertEqual(engine.baseline.rank(q), [])
                self.assertEqual(engine.rank(q,enabled=True), [])

    def test_unpinned_invalid_path_bad_url_and_local(self):
        a=row("cobalt-lantern")
        candidates=[
            {k:v for k,v in a.items() if k!="pin"},
            dict(a,pin="x"*40),
            dict(a,path="skills/other-name/SKILL.md"),
            dict(a,url="https://example.invalid/skill"),
            dict(name="cobalt-lantern",source="local",path="cobalt-lantern/SKILL.md"),
        ]
        for item in candidates:
            with self.subTest(item=item):
                engine=companion.Search([item])
                self.assertEqual(engine.rank("coblat lantrn",enabled=True), [])

    def test_narrow_query_and_format_refusals(self):
        ordinary=companion.NamedTypos([row("cobalt-lantern")])
        output=companion.NamedTypos([row("spreadsheet-lantern")])
        for q in (
            "coblat", "coblat lantrn x", "coblat/l ant ern", "coblat,lantrn",
            "coblat lantrñ", "coblat lantrn\t", "coblat 12345",
            "coblat lantrn extra command", "please coblat lantrn",
            "coblat lantrn pdf", "coblat lantrn excel", "unknown unknown",
            "a"*65, "coblat " + "a"*21,
        ):
            with self.subTest(q=q):
                self.assertEqual(ordinary.suggest(q), [])
        self.assertEqual(output.suggest("spredsheet lantrn"), [])
        self.assertEqual(output.suggest("spreadsheet lantrn"), [])

    def test_shortlist_row_cap_and_limit_disable(self):
        item=row("cobalt-lantern")
        with patch.object(companion,"MAX_ROWS",1):
            self.assertEqual(companion.NamedTypos([item,item]).suggest("coblat lantrn"),[])
        engine=companion.Search([item])
        self.assertEqual(engine.rank("coblat lantrn",0,enabled=True),[])
        self.assertEqual(engine.rank("coblat lantrn",enabled=1),[])

    def test_every_nonempty_lexical_result_preserved(self):
        rows=list(find.candidates())
        engine=companion.Search(rows)
        names=sorted({r["name"] for r in rows})
        queries=names + [
            "remotion subtitles","a4 pdf","ticket triage","seo audit",
            "email sequence","tradeoffs","Jupyter notebook","browser keyboard journey",
            "word document","editable Excel PowerPoint","offline html table graph",
        ]
        for q in queries:
            expected=engine.baseline.rank(q,5)
            with self.subTest(q=q):
                self.assertTrue(expected)
                actual=engine.rank(q,5,enabled=True)
                self.assertEqual(json.dumps(actual),json.dumps(expected))
                self.assertEqual(companion.response(actual)["review"],companion.BASE_REVIEW)
        self.assertIsNone(engine._typos)

    def test_cli_baseline_parity_and_opt_in(self):
        def invoke(path,*args):
            return subprocess.run([sys.executable,"-I","-S","-B",str(path),*args],
                                  stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=False)
        for query in ("ticket triage","jupytar notebok"):
            with self.subTest(query=query):
                old=invoke(FINDER_PATH,query,"--limit","3")
                new=invoke(COMPANION,query,"--limit","3")
                self.assertEqual((new.returncode,new.stdout,new.stderr),
                                 (old.returncode,old.stdout,old.stderr))
        opt=invoke(COMPANION,"jupytar notebok","--typo-suggestions")
        self.assertEqual(opt.returncode,0,opt.stderr)
        self.assertEqual(json.loads(opt.stdout)["candidates"][0]["match_mode"],"named-typo-suggestion")
        unknown=invoke(COMPANION,"zznomatchzz","--typo-suggestions")
        self.assertEqual(unknown.returncode,1)
        self.assertEqual(json.loads(unknown.stdout)["candidates"],[])

    def test_companion_does_not_expose_live_modes(self):
        p=subprocess.run([sys.executable,"-I","-S","-B",str(COMPANION),"ticket triage",
                          "--typo-suggestions","--github","example/skills"],
                         stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=False)
        self.assertEqual(p.returncode,2)
        self.assertEqual(p.stdout,b"")


if __name__ == "__main__":
    unittest.main()
