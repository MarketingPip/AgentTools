"""Safe offline fixtures for portable skill tooling."""
import contextlib
import importlib.util
import io
import json
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import call, patch
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "scripts" / "audit-agent-skills.py"
INV = ROOT / "scripts" / "inventory-capabilities.py"

DISCOVERY = ROOT / ".agents" / "skills" / "skill-discovery" / "scripts" / "find.py"


def load_discovery():
    spec = importlib.util.spec_from_file_location("skill_discovery", DISCOVERY)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class PortableSkillsTests(unittest.TestCase):
    def test_inventory_json_does_not_expose_paths(self):
        data = json.loads(subprocess.check_output([sys.executable, str(INV), "--json"], text=True))
        self.assertEqual(data["schema"], "agenttools.capabilities.v1")
        self.assertIn("python3", data["executables"])
        self.assertTrue(data["project_skills"])
        self.assertNotIn(str(Path.home()), json.dumps(data))

    def inventory_cli(self, checkout):
        script = checkout / "scripts/inventory-capabilities.py"
        script.parent.mkdir(parents=True, exist_ok=True)
        script.write_bytes(INV.read_bytes())
        result = subprocess.run(
            [sys.executable, "-I", "-S", str(script), "--json"],
            capture_output=True, text=True, timeout=5,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, "")
        self.assertNotIn(str(checkout), result.stdout)
        return json.loads(result.stdout)

    def test_inventory_only_admits_regular_project_markers(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d).resolve()
            checkout = root / "checkout"
            skills = checkout / ".agents/skills"
            local = skills / "local-good"
            local.mkdir(parents=True)
            (local / "SKILL.md").write_text("synthetic marker content")
            (skills / "directory-marker/SKILL.md").mkdir(parents=True)
            outside = root / "outside"
            outside.mkdir()
            (outside / "SKILL.md").write_text("synthetic external marker")
            for name in ("link-marker", "dangling-marker"):
                (skills / name).mkdir()
            try:
                (skills / "link-marker/SKILL.md").symlink_to(outside / "SKILL.md")
                (skills / "dangling-marker/SKILL.md").symlink_to(root / "missing")
                (skills / "unrelated-package").symlink_to(outside, target_is_directory=True)
            except OSError:
                self.skipTest("Symlinks unavailable")
            data = self.inventory_cli(checkout)
            self.assertEqual(data["project_skills"], ["local-good"])
            self.assertFalse(data["project_skills_incomplete"])
            self.assertNotIn("synthetic external marker", json.dumps(data))
            self.assertNotIn("unrelated-package", json.dumps(data))
            index = root / "empty-index.json"
            index.write_text("{}")
            finder = load_discovery()
            names = [row["name"] for row in finder.candidates(index, skills)]
            self.assertEqual(data["project_skills"], names)

    def test_inventory_refuses_symbolic_project_skill_containers(self):
        for alias in (".agents", ".agents/skills"):
            with self.subTest(alias=alias), tempfile.TemporaryDirectory() as d:
                root = Path(d).resolve()
                checkout = root / "checkout"
                checkout.mkdir()
                target = root / "unrelated-directory"
                source = target / "skills" if alias == ".agents" else target
                (source / "unrelated-marker").mkdir(parents=True)
                (source / "unrelated-marker/SKILL.md").write_text("synthetic external marker")
                link = checkout / alias
                link.parent.mkdir(parents=True, exist_ok=True)
                try:
                    link.symlink_to(target, target_is_directory=True)
                except OSError:
                    self.skipTest("Symlinks unavailable")
                data = self.inventory_cli(checkout)
                self.assertEqual(data["project_skills"], [])
                self.assertTrue(data["project_skills_incomplete"])
                self.assertNotIn("unrelated-marker", json.dumps(data))

    def test_inventory_preserves_positive_markers_when_one_probe_is_denied(self):
        spec = importlib.util.spec_from_file_location("project_inventory", INV)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        with tempfile.TemporaryDirectory() as d:
            root = Path(d).resolve()
            for name in ("a-accessible", "b-denied", "c-accessible"):
                p = root / ".agents/skills" / name
                p.mkdir(parents=True)
                (p / "SKILL.md").write_text("synthetic")
            denied = root / ".agents/skills/b-denied/SKILL.md"
            lstat = Path.lstat

            def metadata(path, *args, **kwargs):
                if path == denied:
                    raise PermissionError("synthetic metadata denial")
                return lstat(path, *args, **kwargs)

            with patch.object(Path, "lstat", metadata), \
                    patch.object(Path, "open", side_effect=AssertionError("unexpected content read")):
                data = module.inventory(root)
            self.assertEqual(data["project_skills"], ["a-accessible", "c-accessible"])
            self.assertTrue(data["project_skills_incomplete"])
            self.assertNotIn(str(root), json.dumps(data))

    def test_inventory_distinguishes_confirmed_absent_container(self):
        with tempfile.TemporaryDirectory() as d:
            checkout = Path(d).resolve() / "empty-checkout"
            data = self.inventory_cli(checkout)
            self.assertEqual(data["project_skills"], [])
            self.assertFalse(data["project_skills_incomplete"])

    def test_positive_fixture(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "sample"
            p.mkdir()
            (p / "SKILL.md").write_text("---\nname: sample\ndescription: Test skill\n---\n\n# Sample\n")
            r = subprocess.run([sys.executable, str(AUDIT), "--root", d], capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)

    def test_negative_missing_link(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "sample"
            p.mkdir()
            (p / "SKILL.md").write_text("---\nname: sample\ndescription: Test skill\n---\n\n[Bad](missing.md)\n")
            r = subprocess.run([sys.executable, str(AUDIT), "--root", d], capture_output=True, text=True)
            self.assertNotEqual(r.returncode, 0)
            self.assertIn("missing local reference", r.stderr)


class SkillDiscoveryRefreshTests(unittest.TestCase):
    REPO = "sample-org/sample-skills"
    BASE = "https://api.github.com/repos/" + REPO
    COMMIT = "a" * 40
    TREE = "b" * 40

    def setUp(self):
        self.discovery = load_discovery()
        self.head = {"sha": self.COMMIT, "commit": {"tree": {"sha": self.TREE}}}
        self.tree = {"sha": self.TREE, "truncated": False, "tree": [
            {"type": "blob", "path": "skills/notes/SKILL.md"},
            {"type": "tree", "path": "skills/ignore/SKILL.md"},
            {"type": "blob", "path": "README.md"},
        ]}

    def test_refresh_pins_blob_urls_to_commit_not_tree(self):
        responses = {
            self.BASE + "/commits/HEAD": self.head,
            self.BASE + "/git/trees/" + self.TREE + "?recursive=1": self.tree,
            # Historical implementation called this endpoint directly.
            self.BASE + "/git/trees/HEAD?recursive=1": self.tree,
        }
        with patch.object(self.discovery, "request", side_effect=responses.__getitem__) as request:
            rows = self.discovery.refresh(self.REPO)
        self.assertEqual(len(rows), 1)
        row = rows[0]
        self.assertEqual(row["pin"], self.COMMIT)
        self.assertEqual(row["url"], "https://github.com/" + self.REPO
                         + "/blob/" + self.COMMIT + "/skills/notes/SKILL.md")
        self.assertEqual(request.call_args_list, [
            call(self.BASE + "/commits/HEAD"),
            call(self.BASE + "/git/trees/" + self.TREE + "?recursive=1"),
        ])

    def test_invalid_commit_or_tree_id_stops_before_tree_fetch(self):
        for head in (
            {"sha": "main", "commit": {"tree": {"sha": self.TREE}}},
            {"sha": self.COMMIT, "commit": {"tree": {"sha": "../../other"}}},
            {"sha": None, "commit": {"tree": {"sha": self.TREE}}},
        ):
            with self.subTest(head=head):
                with patch.object(self.discovery, "request", return_value=head) as request:
                    with self.assertRaises(ValueError):
                        self.discovery.refresh(self.REPO)
                    request.assert_called_once_with(self.BASE + "/commits/HEAD")

    def test_tree_identity_mismatch_fails_closed(self):
        mismatch = {**self.tree, "sha": "c" * 40}
        with patch.object(self.discovery, "request", side_effect=[self.head, mismatch]):
            with self.assertRaisesRegex(ValueError, "tree pin mismatch"):
                self.discovery.refresh(self.REPO)

    def test_truncated_tree_fails_closed(self):
        with patch.object(self.discovery, "request", side_effect=[self.head, {**self.tree, "truncated": True}]):
            with self.assertRaisesRegex(ValueError, "incomplete tree"):
                self.discovery.refresh(self.REPO)

    def test_empty_tree_fails_closed(self):
        with patch.object(self.discovery, "request", side_effect=[self.head, {**self.tree, "tree": []}]):
            with self.assertRaisesRegex(ValueError, "empty tree"):
                self.discovery.refresh(self.REPO)

    def test_invalid_repository_never_requests_network(self):
        with patch.object(self.discovery, "request") as request:
            with self.assertRaises(ValueError):
                self.discovery.refresh("sample-org/..")
            request.assert_not_called()


    def test_refresh_includes_standalone_root_skill(self):
        # Public path identity only: actual video-reader HEAD and root leaf.
        repo = "junglin830/video-reader"
        commit = "72ff9544045dd59837e17fe8d8faac9b09dce2a6"
        tree_sha = "c0b342aa1fa38f9c5b31eaaee075b46b1227e67f"
        head = {"sha": commit, "commit": {"tree": {"sha": tree_sha}}}
        tree = {"sha": tree_sha, "truncated": False, "tree": [
            {"type": "blob", "path": "SKILL.md", "sha": "6368b219d9372f8a470417c388ef761d943afe8d"},
        ]}
        with patch.object(self.discovery, "request", side_effect=[head, tree]):
            rows = self.discovery.refresh(repo)
        self.assertEqual(rows, [{
            "name": "video-reader", "name_basis": "repository-slug", "source": repo,
            "path": "SKILL.md", "pin": commit,
            "url": f"https://github.com/{repo}/blob/{commit}/SKILL.md",
        }])
        self.assertEqual(self.discovery.rank("video reader", rows)[0]["path"], "SKILL.md")

    def test_root_and_nested_index_paths_distinct(self):
        rows = list(self.discovery.upstream(self.REPO, self.COMMIT, ["SKILL.md", "skills/notes/SKILL.md"]))
        self.assertEqual([r["name"] for r in rows], ["sample-skills", "notes"])
        self.assertEqual(rows[0]["name_basis"], "repository-slug")
        self.assertNotIn("name_basis", rows[1])
        self.assertEqual(rows[1]["path"], "skills/notes/SKILL.md")
        self.assertEqual(self.discovery.rank("notes", rows)[0]["name"], "notes")
        # The file basename itself is not a meaningful ranking tag.
        self.assertNotIn("md", self.discovery.features(rows[0])[1])

    def test_root_path_validation_still_fails_closed(self):
        for path in ("NotSKILL.md", "skill.md", "./SKILL.md", "../SKILL.md", "/SKILL.md"):
            with self.subTest(path=path):
                with self.assertRaises(ValueError):
                    list(self.discovery.upstream(self.REPO, self.COMMIT, [path]))



class DecisionLabInputTests(unittest.TestCase):
    """Exercise the actual stdlib CLI on synthetic, independent decision cases."""
    DECIDE = ROOT / ".agents" / "skills" / "decision-lab" / "scripts" / "decide.py"

    def run_case(self, source):
        with tempfile.TemporaryDirectory() as d:
            case = Path(d) / "case.json"
            case.write_text(source, encoding="utf8")
            return subprocess.run([sys.executable, "-I", "-S", str(self.DECIDE), str(case)],
                                  capture_output=True, text=True)

    def test_duplicate_constraints_cannot_turn_denial_into_permission(self):
        for checks in ('"permitted": false, "permitted": true',
                       '"permitted": true, "permitted": false',
                       '"permitted": false, "permit\\u0074ed": true'):
            with self.subTest(checks=checks):
                source = ('{"mode":"regret","required":["permitted"],"scenarios":["s"],'
                          '"options":{"unsafe":{"checks":{' + checks + '},"utility":{"s":1}}}}')
                result = self.run_case(source)
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, "")
                self.assertIn("duplicate JSON object key", result.stderr)
                self.assertNotIn("permitted", result.stderr)

    def test_duplicate_option_utility_and_bayes_keys_rejected(self):
        for source in (
            '{"mode":"regret","required":["ok"],"scenarios":["s"],"options":{"a":{"checks":{"ok":false},"utility":{"s":0}},"a":{"checks":{"ok":true},"utility":{"s":1}}}}',
            '{"mode":"regret","required":["ok"],"scenarios":["s"],"options":{"a":{"checks":{"ok":true},"utility":{"s":0,"s":1}}}}',
            '{"mode":"bayes","prior":0.1,"prior":0.9,"p_e_if_h":0.8,"p_e_if_not_h":0.2}',
            '{"mode":"bayes","mode":"regret","prior":0.1,"p_e_if_h":0.8,"p_e_if_not_h":0.2}',
        ):
            with self.subTest(source=source):
                result = self.run_case(source)
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, "")
                self.assertIn("duplicate JSON object key", result.stderr)

    def test_valid_eligible_and_blocked_and_bayes_preserved(self):
        options = {
            "denied": {"checks":{"permitted":False}, "utility":{"s":1}},
            "local": {"checks":{"permitted":True}, "utility":{"s":0.3}},
        }
        task = {"mode":"regret", "required":["permitted"], "scenarios":["s"], "options":options}
        result = self.run_case(json.dumps(task))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)["choices"], ["local"])
        self.assertEqual(json.loads(result.stdout)["blocked"], {"denied":["permitted"]})
        task["options"].pop("local")
        result = self.run_case(json.dumps(task))
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertEqual(json.loads(result.stdout)["status"], "blocked")
        result = self.run_case(json.dumps({"mode":"bayes","prior":0.1,"p_e_if_h":0.8,"p_e_if_not_h":0.2}))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertAlmostEqual(json.loads(result.stdout)["posterior"], 8/26)


class BoundedTaskLoopGateTests(unittest.TestCase):
    GATE = ROOT / ".agents" / "skills" / "bounded-task-loop" / "scripts" / "gate.py"

    def run_case(self, raw):
        spec = importlib.util.spec_from_file_location("ledger_gate", self.GATE)
        gate = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(gate)
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "ledger.json"
            path.write_text(raw, encoding="utf-8")
            out = io.StringIO()
            with patch.object(sys, "argv", [str(self.GATE), str(path)]), contextlib.redirect_stdout(out):
                exit_code = gate.main()
        return exit_code, json.loads(out.getvalue())

    def test_valid_complete_and_blocked_ledgers_preserve_semantics(self):
        check = {"id": "required-check", "required": True, "status": "pass", "evidence": "receipt.json"}
        record = {"attempts_used": 1, "attempt_budget": 1, "checks": [check]}
        code, result = self.run_case(json.dumps(record))
        self.assertEqual(code, 0)
        self.assertTrue(result["complete"])
        self.assertTrue(result["budget_exhausted"])
        self.assertEqual(result["open_checks"], [])
        for changed, expected in (({"status": "fail"}, ["required-check"]), ({"evidence": ""}, ["required-check"])):
            value = {**record, "checks": [{**check, **changed}]}
            code, result = self.run_case(json.dumps(value))
            self.assertEqual(code, 1)
            self.assertFalse(result["complete"])
            self.assertEqual(result["open_checks"], expected)
        code, result = self.run_case(json.dumps({**record, "attempts_used": 2}))
        self.assertEqual(code, 1)
        self.assertFalse(result["complete"])

    def test_ambiguous_ledger_cannot_claim_completion(self):
        cases = (
            '{"attempts_used":2,"attempt_budget":1,"attempt_budget":2,"checks":[{"id":"a","required":true,"status":"pass","evidence":"receipt"}]}',
            '{"attempts_used":1,"attempt_budget":1,"checks":[{"id":"a","required":true,"status":"fail","status":"pass","evidence":"receipt"}]}',
            '{"attempts_used":1,"attempt_budget":1,"checks":[{"id":"a","required":true,"status":"pass","evidence":"","evidence":"receipt"}]}',
            '{"attempts_used":1,"attempt_budget":1,"checks":[{"id":"a","required":true,"required":false,"status":"fail"},{"id":"b","required":true,"status":"pass","evidence":"receipt"}]}',
            r'{"attempts_used":1,"attempt_budget":1,"checks":[{"id":"a","required":true,"status":"fail","stat\u0075s":"pass","evidence":"receipt"}]}',
            '{"attempts_used":1,"attempt_budget":1,"checks":[{"id":"a","required":true,"status":"fail"}],"checks":[{"id":"b","required":true,"status":"pass","evidence":"receipt"}]}',
        )
        for raw in cases:
            with self.subTest(raw=raw):
                code, result = self.run_case(raw)
                self.assertEqual(code, 2)
                self.assertEqual(result, {"complete": False, "error": "duplicate JSON object key"})

    def test_duplicate_keys_rejected_even_when_last_value_denies(self):
        raw = '{"attempts_used":0,"attempt_budget":1,"checks":[{"id":"a","required":true,"status":"pass","status":"fail","evidence":"receipt"}]}'
        self.assertEqual(self.run_case(raw), (2, {"complete": False, "error": "duplicate JSON object key"}))


if __name__ == "__main__":
    unittest.main()
