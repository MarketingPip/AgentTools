import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import bench
from solvers import solve


class Fixtures(unittest.TestCase):
    def test_grammars(self):
        for family,q,key in [
            ("navigate","Origin? Take 2 steps. Turn around. Take 2 steps.","Yes"),
            ("boolean_expressions","not False and False is","False"),
            ("multistep_arithmetic_two","(-1 + 3) * 8 =","16"),
            ("word_sorting","List: zoo bee ant","ant bee zoo"),
            ("dyck_languages","Input: [ < ( )","> ]"),
            ("web_of_lies","Question: Jim lies. Jo says Jim lies. Does Jo tell the truth?","Yes")]:
            self.assertEqual(solve(family,q),key)

    def test_rejection(self):
        for family,q in [("boolean_expressions","1 is"),("multistep_arithmetic_two","f(1) ="),
                        ("dyck_languages","Input: [ )")]:
            with self.assertRaises(ValueError):
                solve(family,q)

    def test_tamper(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp)/next(iter(bench.MANIFEST["files"]))).write_text("{}")
            with self.assertRaises(ValueError):
                bench.load(Path(tmp))

    def test_controlled_replay(self):
        cases = {("group",i):("synthetic","yes") for i in range(3)}
        def simulate(port,model,prompt):
            if model=="B":
                raise OSError()
            return "yes" if prompt.startswith(bench.GUIDE) else "no"
        with tempfile.TemporaryDirectory() as d, patch.object(bench,"complete",side_effect=simulate) as call:
            out=Path(d)/"out"
            with self.assertRaises(ValueError):
                bench.trial(cases,["A","C"],3,1,out,8080,11)
            call.assert_not_called()
            report=bench.trial(cases,["A","C"],3,1,out,8080,12)
            self.assertEqual(call.call_count,12)
            self.assertEqual(report["C"]["gain"],3)
            self.assertNotIn("synthetic",out.read_text())
            with self.assertRaises(FileExistsError):
                bench.trial(cases,["A"],3,1,out,8080,12)
            with self.assertRaises(RuntimeError):
                bench.trial(cases,["B"],3,1,Path(d)/"err",8080,12)

    def test_saved_results(self):
        data=json.loads((bench.HERE/"offline.json").read_text())
        self.assertEqual(sum(r["correct"] for f,r in data.items() if f in bench.SUPPORTED),1500)
        hashes={r["name"]:r["sha256"] for r in map(json.loads,(bench.HERE/"staged.jsonl").read_text().splitlines())}
        self.assertEqual(hashes,bench.MANIFEST["files"])


if __name__=="__main__":
    unittest.main()
