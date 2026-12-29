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

    def test_reject_json_unicode_escaped_conversation_links(self):
        for text in (
            r'{"url":"https:\u002f\u002fchatgpt.com\u002fshare\u002fsynthetic"}',
            r'{"url":"https://claude\u002eai/chat/synthetic"}',
            r'{"url":"https:\u002F\u002Fgemini.google.com\u002Fapp\u002Fsynthetic"}',
        ):
            with self.subTest(text=text):
                self.assertTrue(has_chat_link(text))
        self.assertFalse(has_chat_link(r'{"path":"\u002e\u002fdata\u002fsynthetic.json"}'))

    def test_reject_mixed_json_and_url_escaping(self):
        for text in (
            r'{"url":"https:\u00252F\u00252Fchatgpt.com\u00252Fshare\u00252Fsynthetic"}',
            r'{"url":"https:\u005c/\u005c/claude.ai\u005c/chat\u005c/synthetic"}',
            r'{"url":"https://gemini.google.com\u0026#47;app\u0026#47;synthetic"}',
        ):
            with self.subTest(text=text):
                self.assertTrue(has_chat_link(text))
        for text in (
            r'{"path":"\u00252elocal\u00252ftrace.json"}',
            r'{"url":"https:\u005c/\u005c/chatgpt.com\u005c/features"}',
            r'{"url":"https://example.com\u0026#47;share\u0026#47;synthetic"}',
        ):
            with self.subTest(text=text):
                self.assertFalse(has_chat_link(text))

    def test_scan_trace_formats_without_echoing_content(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            for fmt in ("jsonl", "ndjson", "log"):
                (root / ("trace." + fmt)).write_text('{"url":"https://chatgpt.com/c/synthetic"}\n')
            (root / "safe.jsonl").write_text('{"fixture":"./local.json"}\n')
            self.assertEqual(example_violations(root), [Path("trace.jsonl"), Path("trace.log"), Path("trace.ndjson")])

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
