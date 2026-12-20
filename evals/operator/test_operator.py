import http.server
import json
import subprocess
import sys
import tempfile
import threading
import unittest
from pathlib import Path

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


if __name__ == "__main__":
    unittest.main()
