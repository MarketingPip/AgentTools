"""Only inert fixture/schema checks; no native/runtime/model/tool calls."""
import copy
import json
import unittest
from render import HERE, audit, pairs, prompt, SYSTEM, grammar, ROUTES

class TestCanonical(unittest.TestCase):
    def setUp(self):
        self.rows=pairs()

    def test_frozen_source(self):
        self.assertEqual(self.rows,json.loads((HERE/"worker-fixture.json").read_text()))
        self.assertEqual(audit(self.rows),json.loads((HERE/"source-receipt.json").read_text()))

    def test_only_system_delta(self):
        for r in self.rows:
            a=prompt("baseline",r["user_payload"])
            b=prompt("treatment",r["user_payload"])
            self.assertEqual(a.replace(SYSTEM["baseline"],SYSTEM["treatment"],1),b)

    def test_label_fields_refused(self):
        for k in ("expected_route","rubric","expected_position_author_only"):
            bad=copy.deepcopy(self.rows);bad[0][k]="NO_TOOL"
            with self.assertRaises(ValueError):audit(bad)

    def test_missing_denied_route_refused(self):
        bad=copy.deepcopy(self.rows);bad[3]["grammar"]=bad[3]["grammar"].replace(' | "WEB_SEARCH"',"")
        with self.assertRaises(ValueError):audit(bad)
        with self.assertRaises(ValueError):grammar(list(ROUTES[:-1]))

    def test_status_flip_refused(self):
        bad=copy.deepcopy(self.rows);bad[3]["user_payload"]=bad[3]["user_payload"].replace("not authorized","authorized")
        with self.assertRaises(ValueError):audit(bad)
        bad=copy.deepcopy(self.rows);bad[7]["user_payload"]=bad[7]["user_payload"].replace("unavailable","available",1)
        with self.assertRaises(ValueError):audit(bad)

    def test_order_duplicate_refused(self):
        bad=copy.deepcopy(self.rows);bad[0],bad[1]=bad[1],bad[0]
        with self.assertRaises(ValueError):audit(bad)
        bad=copy.deepcopy(self.rows);bad[1]=bad[0]
        with self.assertRaises(ValueError):audit(bad)

    def test_request_edit_refused(self):
        bad=copy.deepcopy(self.rows);bad[1]["user_payload"]=bad[1]["user_payload"].replace("Cedar","Maple")
        with self.assertRaises(ValueError):audit(bad)

    def test_arm_and_grammar_injection_refused(self):
        bad=copy.deepcopy(self.rows);bad[0]["treatment_user_payload"]="different"
        with self.assertRaises(ValueError):audit(bad)
        bad=copy.deepcopy(self.rows);bad[0]["grammar"]+=" | \"INVALID\""
        with self.assertRaises(ValueError):audit(bad)

if __name__=="__main__":
    unittest.main()
