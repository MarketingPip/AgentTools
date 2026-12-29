"""Safe offline fixtures for portable skill tooling."""
import importlib.util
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


if __name__ == "__main__":
    unittest.main()
