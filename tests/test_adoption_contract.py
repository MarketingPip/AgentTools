"""Positive and negative examples for the offline share-link policy."""
from pathlib import Path
import runpy
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parents[1]
POLICY = runpy.run_path(str(ROOT / "scripts/example-link-policy.py"))
has_chat_link = POLICY["has_chat_link"]
example_violations = POLICY["example_violations"]


class ExamplePolicyTests(unittest.TestCase):
    def test_reject_known_conversation_urls_across_formats(self):
        for text in (
            "[transcript](https://chatgpt.com/share/example)",
            "[receipt]: https://chat.openai.com/c/example",
            "https://chatgpt.com/g/readme/c/synthetic",
            "<a href='/go?to=https%3A%2F%2Fclaude.ai%2Fshare%2Fexample'>example</a>",
            "https://gemini.google.com&#47;share&#47;example",
            "https://g.co/gemini/share/example",
            "https://www.perplexity.ai/search/fixture",
            "https://grok.com/share/example",
            "https://copilot.microsoft.com/shares/synthetic",
            "https://poe.com/s/fixture",
            "https://chatgpt.com:443/share/synthetic",
            r"https:\/\/chatgpt.com\/share\/synthetic",
        ):
            with self.subTest(text=text):
                self.assertTrue(has_chat_link(text))

    def test_allow_docs_and_local_fixtures(self):
        for text in (
            "[fixture](./fixtures/task.json)",
            "https://developers.openai.com/codex/skills/",
            "https://chatgpt.com/features",
            "https://github.com/example/project",
            "https://not-chatgpt.com/share/fixture",
            "https://chatgpt.com/sharing-policy",
            "https://claude.ai/share-terms",
        ):
            with self.subTest(text=text):
                self.assertFalse(has_chat_link(text))

    def test_scan_only_reports_text_paths(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "example.mjs").write_text("https://claude.ai/chat/synthetic")
            (root / "fixture.md").write_text("[fixture](fixture.png)")
            (root / "fixture.png").write_bytes(b"\xff\x00")
            (root / "node_modules").mkdir()
            (root / "node_modules" / "excluded.md").write_text("https://claude.ai/chat/example")
            self.assertEqual(example_violations(root), [Path("example.mjs")])


if __name__ == "__main__":
    unittest.main()
