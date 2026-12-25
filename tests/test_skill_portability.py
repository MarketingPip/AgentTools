from pathlib import Path
import json
import runpy
import subprocess
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/skill-portability.py"
mod = runpy.run_path(str(SCRIPT))
manifest = mod["manifest"]
blob_sha = mod["blob_sha"]
ManifestError = mod["ManifestError"]


class SkillPortability(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name).resolve()
        self.rows = []
        self.write(".agents/README.md", "[alpha](skills/alpha/SKILL.md)\n[beta](skills/beta/SKILL.md)")
        self.write("skills/README.md", "[legacy](legacy/SKILL.md)")
        self.write(".agents/skills/alpha/SKILL.md",
                   "---\nname: alpha\ndescription: test\n---\n[fixture](refs/fixture.md)\n[dep](../../../docs/required.md)\n")
        self.write(".agents/skills/alpha/refs/fixture.md", "[upstream](https://example.org/thing)\n")
        self.write(".agents/skills/beta/SKILL.md",
                   "---\nname: beta\ndescription: test\n---\n[local](asset.bin)\n[anchor](#sample)\n")
        self.write(".agents/skills/beta/asset.bin", b"binary")
        self.write("skills/legacy/SKILL.md", "---\nname: legacy\ndescription: test\n---\n")
        self.write("docs/required.md", "full checkout dependency")

    def write(self, rel, content, mode="100644"):
        self.rows = [e for e in self.rows if e["path"] != rel]
        q = self.root / rel
        q.parent.mkdir(parents=True, exist_ok=True)
        data = content.encode() if isinstance(content, str) else content
        q.write_bytes(data)
        self.rows.append({"path": rel, "mode": mode, "type": "blob", "sha": blob_sha(data)})

    def test_canonical_legacy_and_contained_classification(self):
        a = manifest(self.root, self.rows)
        self.assertEqual(a, manifest(self.root, list(reversed(self.rows))))
        by_name = {p["name"]: p for p in a["packages"]}
        self.assertEqual(by_name["alpha"]["packaging"], "full-checkout-required")
        self.assertEqual(by_name["alpha"]["outsidePaths"], ["docs/required.md"])
        self.assertEqual(len(by_name["alpha"]["insideLinks"]), 1)
        self.assertEqual(by_name["alpha"]["outsideObjects"][0]["sha"], blob_sha(b"full checkout dependency"))
        self.assertEqual(by_name["beta"]["packaging"], "self-contained-link-candidate")
        self.assertEqual(by_name["beta"]["outsideLinks"], [])
        self.assertEqual(by_name["legacy"]["packaging"], "legacy-reference-not-install-root")
        self.assertEqual({p["detachedRuntime"] for p in a["packages"]}, {"not-verified"})
        self.assertEqual(len(a["sourceFingerprint"]), 64)

    def rewrite_alpha(self, raw):
        self.write(".agents/skills/alpha/SKILL.md",
                   "---\nname: alpha\ndescription: test\n---\n[bad](" + raw + ")")

    def test_missing_link(self):
        self.rewrite_alpha("missing.md")
        with self.assertRaisesRegex(ManifestError, "missing exact tracked path"):
            manifest(self.root, self.rows)

    def test_escape_encoded_escape_and_absolute(self):
        for raw in ("../../../../outside.md", "%2e%2e/%2e%2e/%2e%2e/%2e%2e/foo",
                    "/etc/passwd", "C:/secret", "file:///tmp/private", "javascript:alert",
                    "foo%5cbar", "foo%ZZ"):
            with self.subTest(raw=raw):
                self.rewrite_alpha(raw)
                with self.assertRaises(ManifestError):
                    manifest(self.root, self.rows)

    def test_casefold_ambiguous_path(self):
        self.write("docs/Required.md", "ambiguous target")
        with self.assertRaisesRegex(ManifestError, "ambiguous case-folded path"):
            manifest(self.root, self.rows)

    def test_exact_case_mismatch(self):
        self.rewrite_alpha("../../../docs/Required.md")
        with self.assertRaisesRegex(ManifestError, "missing exact tracked path"):
            manifest(self.root, self.rows)

    def test_symlink_and_submodule_refusal(self):
        self.write("docs/required.md", "../secret", mode="120000")
        with self.assertRaisesRegex(ManifestError, "symlink or submodule"):
            manifest(self.root, self.rows)
        self.rows = [e for e in self.rows if e["path"] != "docs/required.md"]
        self.rows.append({"path": "docs/required.md", "mode": "160000", "type": "commit", "sha": "1"*40})
        with self.assertRaisesRegex(ManifestError, "symlink or submodule"):
            manifest(self.root, self.rows)

    def test_modified_source_hash(self):
        (self.root / ".agents/skills/alpha/SKILL.md").write_text("modified")
        with self.assertRaisesRegex(ManifestError, "Markdown Git hash mismatch"):
            manifest(self.root, self.rows)

    def test_nested_reference_dependency(self):
        self.write(".agents/skills/beta/notes.md", "[external]: ../../../docs/required.md\n")
        packages = {p["name"]: p for p in manifest(self.root, self.rows)["packages"]}
        self.assertEqual(packages["beta"]["outsidePaths"], ["docs/required.md"])

    def test_duplicate_tree_path(self):
        with self.assertRaisesRegex(ManifestError, "duplicate tracked path"):
            manifest(self.root, self.rows + self.rows[:1])

    def test_duplicate_canonical_legacy_name(self):
        self.write("skills/alpha/SKILL.md", "---\nname: alpha\ndescription: test\n---\n")
        self.write("skills/README.md","[legacy](legacy/SKILL.md)\n[alpha](alpha/SKILL.md)")
        with self.assertRaisesRegex(ManifestError, "ambiguous canonical/legacy name"):
            manifest(self.root, self.rows)

    def test_fenced_examples_do_not_create_dependencies(self):
        self.write(".agents/skills/beta/SKILL.md",
                   "---\nname: beta\ndescription: test\n---\n```md\n[example](missing.md)\n```\n")
        m = {p["name"]: p for p in manifest(self.root, self.rows)["packages"]}
        self.assertEqual(m["beta"]["outsidePaths"], [])
        self.assertEqual(m["beta"]["insideLinks"], [])

    def test_index_phantom_package_refused(self):
        self.write(".agents/README.md", "[alpha](skills/alpha/SKILL.md)\n[beta](skills/beta/SKILL.md)\n[ghost](skills/ghost/SKILL.md)")
        with self.assertRaisesRegex(ManifestError, "index roster mismatch"):
            manifest(self.root, self.rows)

    def test_git_tree_mode(self):
        def git(*args):
            return subprocess.run(["git", *args], cwd=self.root, check=True, capture_output=True)
        git("init", "-q")
        git("add", ".")
        git("-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid", "commit", "-qm", "fixture")
        tree = mod["git_tree"](self.root, "HEAD")
        out = manifest(self.root, tree)
        self.assertEqual(out, manifest(self.root, self.rows))

    def test_cli_roundtrip_and_truncated_refusal(self):
        snapshot = self.root / "tree.json"
        out = self.root / "receipt.json"
        snapshot.write_text(json.dumps({"truncated": False, "tree": self.rows}))
        args = ["python3", str(SCRIPT), "--root", str(self.root), "--tree-json", str(snapshot)]
        r = subprocess.run(args + ["--output", str(out)], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        r = subprocess.run(args + ["--check", str(out)], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        out.write_text("{}")
        r = subprocess.run(args + ["--check", str(out)], capture_output=True, text=True)
        self.assertNotEqual(r.returncode, 0)
        snapshot.write_text(json.dumps({"truncated": True, "tree": self.rows}))
        r = subprocess.run(args, capture_output=True, text=True)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("untruncated", r.stderr)


if __name__ == "__main__":
    unittest.main()
