import http.server
import contextlib
import io
import runpy
import json
import subprocess
import sys
import tempfile
import threading
import unittest
from pathlib import Path
from unittest.mock import patch

from score import HERE, score
from run_local import dataset

ROOT = HERE.parents[1]
DRIVER = ROOT / ".agents/skills/agent-operator/scripts/replay.py"


class Stub(http.server.BaseHTTPRequestHandler):
    def log_message(self,*args):
        pass

    def do_POST(self):
        request = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        self.server.calls.append(request)
        self.send_response(200)
        self.end_headers()
        self.wfile.write(json.dumps(dict(model="stub",choices=[dict(message=dict(content="18"))])).encode())


class TestOperator(unittest.TestCase):
    def test_controls(self):
        with tempfile.TemporaryDirectory() as d:
            for name, budget, expected in [("good",2,0),("limited",0,2)]:
                out = Path(d)/name
                r = subprocess.run([sys.executable,str(DRIVER),"chart",str(out),"--budget-mib",str(budget)],capture_output=True)
                self.assertEqual(r.returncode, expected, r.stderr)
                events = [json.loads(s)["event"] for s in (out/"events.jsonl").read_text().splitlines()]
                self.assertEqual("start" in events, bool(budget))
                self.assertEqual(events[-1],"passed" if budget else "blocked")

    def test_scoring(self):
        r = score({"x":[1,2,3]}, {"x":[True,2]}, {"x":[1]})["x"]
        self.assertEqual((r["wins"],r["regressions"],r["both_failed"]),([1],[2],[3]))

    def test_pairing(self):
        with tempfile.TemporaryDirectory() as d, http.server.HTTPServer(("127.0.0.1",0),Stub) as server:
            server.calls = []
            thread = threading.Thread(target=server.serve_forever,daemon=True)
            thread.start()
            try:
                out = Path(d)/"output"
                gsm = Path(d)/"fixture"
                gsm.write_text(json.dumps(dict(question="six times three",answer="#### 18")))
                self.assertEqual(dataset(gsm,1)[1]["math"], [18])
                subprocess.run([sys.executable,str(HERE/"run_local.py"),str(out),"--port",str(server.server_port),
                                "--model","stub","--gsm",str(gsm)],check=True,capture_output=True,timeout=25)
                self.assertEqual(len(server.calls),50)
                for arm in ("kit","baseline"):
                    self.assertEqual(json.loads((out/(arm+".json")).read_text())["math"],[18])
            finally:
                server.shutdown()
                thread.join()



class ReplayTerminalTests(unittest.TestCase):
    """Real offline CLI replay on a minimal detached checkout."""

    def layout(self, root, job):
        repo = root / "checkout"
        driver = repo / ".agents/skills/agent-operator/scripts/replay.py"
        driver.parent.mkdir(parents=True)
        driver.write_bytes(DRIVER.read_bytes())
        skill = {"chart": "web-table-chart", "brief": "document-export"}[job]
        folder = repo / ".agents/skills" / skill
        (folder / "scripts").mkdir(parents=True)
        (folder / "SKILL.md").write_text("Synthetic local fixture.\n", encoding="utf-8")
        return driver, folder

    def invoke(self, root, driver, job):
        out = root / "out"
        result = subprocess.run(
            [sys.executable, "-I", "-S", str(driver), job, str(out), "--budget-mib", "5"],
            capture_output=True, text=True, timeout=5,
        )
        events = [json.loads(line) for line in (out / "events.jsonl").read_text().splitlines()]
        self.assertEqual([json.loads(line) for line in result.stdout.splitlines()], events)
        self.assertEqual(result.stderr, "")
        return result.returncode, events

    def test_missing_or_nonregular_reviewed_entry_stops_before_dispatch(self):
        for kind in ("missing", "directory", "symlink"):
            with self.subTest(kind=kind), tempfile.TemporaryDirectory() as d:
                root = Path(d).resolve()
                driver, folder = self.layout(root, "chart")
                entry = folder / "scripts/chart.py"
                marker = root / "dispatch-marker"
                if kind == "directory":
                    entry.mkdir()
                elif kind == "symlink":
                    outside = root / "external.py"
                    outside.write_text(
                        "from pathlib import Path\nPath(" + repr(str(marker)) + ").touch()\n",
                        encoding="utf-8",
                    )
                    entry.symlink_to(outside)
                code, events = self.invoke(root, driver, "chart")
                self.assertEqual(code, 2)
                self.assertEqual([e["event"] for e in events], ["selected", "preflight", "blocked"])
                self.assertFalse(marker.exists())

    def test_symlink_guide_is_not_reported_as_reviewed(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d).resolve()
            driver, folder = self.layout(root, "chart")
            guide = folder / "SKILL.md"
            outside = root / "external-guide.md"
            outside.write_text("Synthetic unreviewed guide", encoding="utf-8")
            guide.unlink()
            guide.symlink_to(outside)
            code, events = self.invoke(root, driver, "chart")
            self.assertEqual(code, 2)
            self.assertEqual([e["event"] for e in events], ["blocked"])

    def test_unavailable_disk_budget_stops_with_terminal_record(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d).resolve()
            driver, folder = self.layout(root, "chart")
            replay = runpy.run_path(str(driver))["replay"]
            out = root / "out"
            stream = io.StringIO()
            with patch("shutil.disk_usage", side_effect=OSError("synthetic unavailable")), \
                    contextlib.redirect_stdout(stream):
                code = replay("chart", out, 5)
            events = [json.loads(line) for line in (out / "events.jsonl").read_text().splitlines()]
            self.assertEqual([json.loads(line) for line in stream.getvalue().splitlines()], events)
            self.assertEqual(code, 2)
            self.assertEqual([e["event"] for e in events], ["selected", "blocked"])

    def test_output_symlink_cannot_be_reported_as_verified_artifact(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d).resolve()
            driver, folder = self.layout(root, "brief")
            outside = root / "external-artifact.pdf"
            outside.write_bytes(b"synthetic external bytes")
            (folder / "scripts/export.py").write_text(
                "from pathlib import Path\nimport sys\nPath(sys.argv[-1]).symlink_to("
                + repr(str(outside)) + ")\n", encoding="utf-8",
            )
            code, events = self.invoke(root, driver, "brief")
            self.assertEqual(code, 1)
            self.assertEqual([e["event"] for e in events],
                             ["selected", "preflight", "start", "exit", "failed"])
            self.assertEqual(events[-2]["code"], 0)
            self.assertEqual(outside.read_bytes(), b"synthetic external bytes")

    def test_missing_chart_oracle_finishes_with_failed_record(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d).resolve()
            driver, folder = self.layout(root, "chart")
            (folder / "scripts/chart.py").write_text(
                "from pathlib import Path\nimport sys\np=Path(sys.argv[-1]); p.mkdir()\n"
                "for name in ('series.csv', 'chart.svg', 'receipt.json'):\n"
                "    (p / name).write_text('synthetic')\n", encoding="utf-8",
            )
            code, events = self.invoke(root, driver, "chart")
            self.assertEqual(code, 1)
            self.assertEqual([e["event"] for e in events],
                             ["selected", "preflight", "start", "exit", "failed"])
            self.assertEqual(events[-2]["code"], 0)


if __name__ == "__main__":
    unittest.main()
