import hashlib
import json
from pathlib import Path
import subprocess
import sys
import unittest

from normalize import normalize

ROOT = Path(__file__).resolve().parent
FIXTURE = ROOT / "synthetic.json"
MANIFEST = ROOT / "synthetic-manifest.json"


class EvidenceTests(unittest.TestCase):
    def test_forward_exact_tie_and_receipt(self):
        raw = FIXTURE.read_bytes()
        out = normalize(raw, json.loads(MANIFEST.read_bytes()), "2025-01-02", "USD", "CAD", "2.02")
        self.assertEqual(out["rounded_amount"], "2.52")
        self.assertEqual(out["published_rate"], "1.2500")
        self.assertEqual(out["observation_date"], "2025-01-02")
        self.assertEqual(out["retrieved_at"], "2025-01-07T12:00:00-05:00")
        self.assertEqual(out["capture_kind"], "synthetic")
        self.assertEqual(out["operation"], "multiply")
        self.assertEqual(out["source_sha256"], hashlib.sha256(raw).hexdigest())

    def test_inverse_not_multiplication(self):
        out = self.run_capture(src="CAD", dest="USD", amount="10.00")
        self.assertEqual(out["rounded_amount"], "8.00")
        self.assertEqual(out["operation"], "divide")
        self.assertEqual(self.run_capture(src="CAD", dest="USD", amount="1", on="2025-01-03")["rounded_amount"], "0.71")

    def test_holiday_and_weekend_not_zero_or_nearest(self):
        for absent in ["2025-01-01", "2025-01-04"]:
            with self.subTest(absent=absent):
                out = self.run_capture(on=absent)
                self.assertEqual(out["status"], "unavailable")
                self.assertIsNone(out["observation_date"])
                self.assertNotIn("rounded_amount", out)

    def test_retrieval_date_not_observation(self):
        with self.assertRaisesRegex(ValueError, "outside capture window"):
            self.run_capture(on="2025-01-07")
        with self.assertRaisesRegex(ValueError, "newer than capture"):
            self.run_capture(on="2025-01-03", patch={"retrieved_at": "2025-01-03T01:00:00+00:00"})

    def test_bad_units(self):
        with self.assertRaisesRegex(ValueError, "wrong audited capture units"):
            self.run_capture(patch={"units": "USD per 1 CAD"})
        data = json.loads(FIXTURE.read_bytes())
        data["seriesDetail"]["FXUSDCAD"]["metadata"]["unit"] = "US dollars per Canadian dollar"
        with self.assertRaisesRegex(ValueError, "source unit"):
            self.run_capture(data=data)
        data["seriesDetail"]["FXUSDCAD"]["label"] = "CAD/USD"
        with self.assertRaisesRegex(ValueError, "metadata conflicts"):
            self.run_capture(data=data)

    def test_source_failure_is_error(self):
        with self.assertRaisesRegex(ValueError, "HTTP 503"):
            self.run_capture(patch={"http_status": 503})

    def test_reject_duplicate_observations(self):
        data = json.loads(FIXTURE.read_bytes())
        data["observations"].append(data["observations"][0])
        with self.assertRaisesRegex(ValueError, "duplicate"):
            self.run_capture(data=data)

    def test_reject_wrong_currencies_and_source(self):
        with self.assertRaisesRegex(ValueError, "currencies"):
            self.run_capture(dest="EUR")
        with self.assertRaisesRegex(ValueError, "wrong source URL"):
            self.run_capture(patch={"source_url": "https://example.org"})

    def test_exact_decimal_large_value_and_odd_tie(self):
        self.assertEqual(self.run_capture(amount="2.06")["rounded_amount"], "2.58")
        self.assertEqual(self.run_capture(amount="9007199254740993.02")["rounded_amount"], "11258999068426241.28")
        with self.assertRaisesRegex(ValueError, "decimal string"):
            self.run_capture(amount="NaN")

    def test_cli_exit_codes_and_envelope(self):
        for on, code, result in [
            ("2025-01-02", 0, "verified_capture_observation"),
            ("2025-01-01", 2, "unavailable"),
            ("2025-01-07", 1, "error"),
        ]:
            with self.subTest(on=on):
                out = subprocess.run(
                    [sys.executable, str(ROOT / "normalize.py"), str(FIXTURE), str(MANIFEST), on, "CAD", "USD", "10"],
                    capture_output=True, text=True, check=False,
                )
                self.assertEqual(out.returncode, code)
                self.assertEqual(json.loads(out.stdout)["status"], result)

    def run_capture(self, on="2025-01-02", src="USD", dest="CAD", amount="10", data=None, patch=None):
        manifest = {**json.loads(MANIFEST.read_bytes()), **(patch or {})}
        raw = FIXTURE.read_bytes() if data is None else json.dumps(data).encode()
        return normalize(raw, manifest, on, src, dest, amount)


if __name__ == "__main__":
    unittest.main()
