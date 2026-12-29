"""Physical Git-index fixtures for reproducible portable archives."""
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("pack_offline", ROOT / "scripts/pack-offline.py")
packer = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(packer)


class OfflinePackTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.old_root = packer.ROOT
        self.addCleanup(setattr, packer, "ROOT", self.old_root)
        packer.ROOT = self.root
        self.git("init", "-q")
        self.prompt = self.root / "RUN-ANY-TASK.md"
        self.skill = self.root / ".agents/skills/task-memory/SKILL.md"
        self.skill.parent.mkdir(parents=True)
        self.prompt.write_text("Reviewed prompt\n## What this looks like\nExample\n")
        self.skill.write_text("Reviewed skill\n")
        self.git("add", "--", "RUN-ANY-TASK.md", ".agents/skills/task-memory")

    def git(self, *args, data=None):
        return subprocess.check_output(["git", *args], input=data, cwd=self.root)

    def pack(self, name="out.zip"):
        out = self.root / name
        packer.pack(out, ["task-memory"], 100_000)
        return out

    def test_clean_stage_rebuilds_byte_identical_and_excludes_untracked(self):
        (self.skill.parent / "private-local.txt").write_text("synthetic untracked")
        unrelated = self.root / "unselected.txt"
        unrelated.write_text("synthetic unselected")
        self.git("add", "--", "unselected.txt")
        unrelated.write_text("synthetic unstaged unselected")
        first = self.pack("a.zip")
        second = self.pack("b.zip")
        self.assertEqual(first.read_bytes(), second.read_bytes())
        with zipfile.ZipFile(first) as z:
            entries = json.loads(z.read("SHA256.json"))
            self.assertEqual(set(entries), {"TASK.txt", ".agents/skills/task-memory/SKILL.md"})
            for name, digest in entries.items():
                self.assertEqual(hashlib.sha256(z.read(name)).hexdigest(), digest)

    def test_unstaged_selected_member_refused_until_explicitly_staged(self):
        self.skill.write_text("Synthetic unstaged content\n")
        with self.assertRaisesRegex(ValueError, "unstaged file differs"):
            self.pack()
        self.assertFalse((self.root / "out.zip").exists())
        self.git("add", "--", str(self.skill.relative_to(self.root)))
        with zipfile.ZipFile(self.pack()) as z:
            self.assertEqual(z.read(str(self.skill.relative_to(self.root))), b"Synthetic unstaged content\n")

    def test_unstaged_prompt_refused_before_archive(self):
        self.prompt.write_text("Synthetic unstaged prompt\n")
        with self.assertRaisesRegex(ValueError, "unstaged file differs"):
            self.pack()
        self.assertFalse((self.root / "out.zip").exists())

    def test_intent_to_add_empty_or_nonempty_never_packs_until_staged(self):
        for name, content in (("empty note.txt", b""), ("nonempty note.txt", b"synthetic")):
            rel = self.skill.parent / name
            rel.write_bytes(content)
            self.git("add", "-N", "--", str(rel.relative_to(self.root)))
            with self.assertRaisesRegex(ValueError, "intent-to-add"):
                self.pack()
            self.assertFalse((self.root / "out.zip").exists())
            self.git("add", "--", str(rel.relative_to(self.root)))
        # Unselected ITA is outside the archive, not a reason to block it.
        unrelated = self.root / "unselected-empty.txt"
        unrelated.write_bytes(b"")
        self.git("add", "-N", "--", unrelated.name)
        with zipfile.ZipFile(self.pack()) as z:
            self.assertEqual(z.read(".agents/skills/task-memory/empty note.txt"), b"")
            self.assertEqual(z.read(".agents/skills/task-memory/nonempty note.txt"), b"synthetic")
            self.assertNotIn(unrelated.name, z.namelist())

    def check_flagged_intent(self, flag):
        rel = self.skill.parent / (flag[2:] + ".txt")
        rel.write_bytes(b"")
        name = str(rel.relative_to(self.root))
        self.git("add", "-N", "--", name)
        self.git("update-index", flag, "--", name)
        with self.assertRaisesRegex(ValueError, "intent-to-add"):
            self.pack()
        self.assertFalse((self.root / "out.zip").exists())
        self.git("update-index", "--no-" + flag[2:], "--", name)
        self.git("add", "--", name)
        self.git("update-index", flag, "--", name)
        with zipfile.ZipFile(self.pack()) as z:
            self.assertEqual(z.read(name), b"")

    def test_assume_unchanged_intent_to_add_refused(self):
        self.check_flagged_intent("--assume-unchanged")

    def test_skip_worktree_intent_to_add_refused(self):
        self.check_flagged_intent("--skip-worktree")

    def test_previously_tracked_empty_path_readded_with_intent_refused(self):
        rel = self.skill.parent / "old-empty.txt"
        rel.write_bytes(b"")
        name = str(rel.relative_to(self.root))
        self.git("add", "--", name)
        self.git("-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
                 "commit", "-qm", "Synthetic fixture")
        self.git("rm", "--cached", "--", name)
        self.git("add", "-N", "--", name)
        with self.assertRaisesRegex(ValueError, "intent-to-add"):
            self.pack()
        self.assertFalse((self.root / "out.zip").exists())
        self.git("add", "--", name)
        with zipfile.ZipFile(self.pack()) as z:
            self.assertEqual(z.read(name), b"")

    def test_staged_symlink_refused(self):
        target = self.root / "other.txt"
        target.write_text("synthetic target")
        self.skill.unlink()
        try:
            self.skill.symlink_to(target)
        except OSError:
            self.skipTest("symlinks unavailable")
        self.git("add", "--", str(self.skill.relative_to(self.root)))
        with self.assertRaisesRegex(ValueError, "expected one regular staged"):
            self.pack()
        self.assertFalse((self.root / "out.zip").exists())

    def test_unmerged_index_never_packs_worktree_resolution(self):
        rel = str(self.skill.relative_to(self.root))
        oid = self.git("hash-object", "-w", "--stdin", data=b"synthetic conflict\n").strip()
        self.git("update-index", "--force-remove", "--", rel)
        self.git("update-index", "--index-info", data=b"100644 " + oid + b" 1\t" + rel.encode() + b"\n"
                 + b"100644 " + oid + b" 2\t" + rel.encode() + b"\n")
        with self.assertRaisesRegex(ValueError, "expected one regular staged"):
            self.pack()
        self.assertFalse((self.root / "out.zip").exists())


if __name__ == "__main__":
    unittest.main()
