"""Offline publication rules for text examples, not external uptime checks."""

from html import unescape
from pathlib import Path
import re
from urllib.parse import unquote

TEXT = {
    ".md", ".markdown", ".txt", ".html", ".htm", ".xml", ".svg", ".json", ".yaml",
    ".yml", ".feature", ".py", ".sh", ".js", ".mjs", ".cjs", ".ts", ".tsx",
    ".jsx", ".css", ".csv", ".ipynb", ".jsonl", ".ndjson", ".log",
}
CHAT_LINK = re.compile(r"""(?ix)
    (?<![\w.@-])
    (?:
      (?: www\. )? (?: chatgpt\.com | chat\.openai\.com ) (?::\d{1,5})? / (?: share | c | g/[^/\s]+/c )
      | claude\.ai (?::\d{1,5})? / (?: share | chat )
      | gemini\.google\.com (?::\d{1,5})? / (?: share | app )
      | g\.co (?::\d{1,5})? / gemini/share
      | (?: www\. )? perplexity\.ai (?::\d{1,5})? / search
      | (?: www\. )? grok\.com (?::\d{1,5})? / share
      | copilot\.microsoft\.com (?::\d{1,5})? / shares?
      | poe\.com (?::\d{1,5})? / s
    )
    (?= [/#?] | [^\w/-] | $ )
""")


def normalize_links(text: str) -> str:
    return unescape(unquote(unescape(text))).replace(r"\/", "/")


def has_chat_link(text: str) -> bool:
    normalized = normalize_links(text)
    if CHAT_LINK.search(normalized):
        return True
    # Structured trace exports may spell URL punctuation or ASCII host
    # characters as JSON Unicode escapes. Decode printable ASCII only; do
    # not reinterpret arbitrary escapes or require valid whole-document JSON.
    def ascii_escape(match):
        code = int(match.group(1), 16)
        return chr(code) if 0x20 <= code <= 0x7e else match.group(0)
    decoded = re.sub(r"\\u00([0-9a-fA-F]{2})", ascii_escape, normalized)
    # A decoded ASCII escape can introduce %, & or an escaped slash. Apply
    # the same normalization once more, only when the Unicode pass changed it.
    return decoded != normalized and CHAT_LINK.search(normalize_links(decoded)) is not None


def example_violations(examples: Path) -> list[Path]:
    """Return paths only; don't echo links, tokens or examples into CI logs."""
    return sorted(
        file.relative_to(examples)
        for file in examples.rglob("*")
        if file.is_file() and not file.is_symlink()
        and not ({"node_modules", ".browsers", "run-results"} & set(file.relative_to(examples).parts))
        and (file.suffix.lower() in TEXT or file.name in {".gitignore", "Makefile", "Dockerfile"})
        and has_chat_link(file.read_text(encoding="utf-8"))
    )
