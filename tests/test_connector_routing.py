from pathlib import Path
import runpy
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
HELPER = ROOT / ".agents/skills/connector-routing/scripts/choose.py"
choose = runpy.run_path(str(HELPER))["choose"]


def row(route, state="verified", approved=True, satisfies=True):
    return dict(route=route, state=state, approved=approved, satisfies=satisfies)


class ConnectorRoutingTests(unittest.TestCase):
    def plan(self, intent, *rows, authorized=True):
        return choose(dict(intent=intent, task_authorized=authorized, candidates=list(rows)))

    def test_no_tool_for_direct_answer(self):
        self.assertEqual(self.plan("answer", row("connector"))["decision"], "direct")

    def test_prefer_connector_for_equivalent_read(self):
        self.assertEqual(self.plan("read", row("offline"), row("connector"))["route"], "connector")

    def test_fallback_when_connector_unavailable(self):
        self.assertEqual(self.plan("read", row("connector", "unavailable"), row("offline"))["route"], "offline")

    def test_stale_cache_does_not_satisfy_fresh_request(self):
        self.assertEqual(self.plan("read", row("offline", satisfies=False))["decision"], "blocked")

    def test_task_denial_cannot_be_rerouted(self):
        self.assertEqual(self.plan("read", row("offline"), authorized=False)["reason"], "task_not_authorized")

    def test_no_unknown_or_unapproved_route(self):
        self.assertEqual(self.plan("read", row("connector", "unknown"), row("official-api", approved=False),
                                   row("public-page", "denied"))["decision"], "blocked")

    def test_write_needs_approved_configured_connector(self):
        self.assertEqual(self.plan("write", row("official-api"), row("connector", approved=False))["decision"],
                         "blocked")
        self.assertEqual(self.plan("write", row("connector"))["route"], "connector")

    def test_duplicate_and_ambiguous_observations_fail(self):
        with self.assertRaises(ValueError):
            self.plan("read", row("offline"), row("offline"))
        with self.assertRaises(ValueError):
            self.plan("read", row("connector", approved="yes"))

    def test_cli_rejects_conflicting_duplicate_authority(self):
        for record in (
            '{"intent":"read","task_authorized":false,"task_authorized":true,"candidates":[]}',
            '{"intent":"read","task_authorized":true,"candidates":[{"route":"offline",'
            '"state":"denied","state":"verified","approved":true,"satisfies":true}]}',
        ):
            result = subprocess.run([sys.executable, "-I", "-S", str(HELPER)], input=record,
                                    text=True, capture_output=True, timeout=3)
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(result.stdout, "")
            self.assertIn("duplicate JSON key", result.stderr)


if __name__ == "__main__":
    unittest.main()
