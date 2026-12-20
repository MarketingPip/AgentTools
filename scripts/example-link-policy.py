"""Offline publication rules for text examples, not external uptime checks."""

from html import unescape
from pathlib import Path
import re
from urllib.parse import unquote

TEXT = {
    ".md", ".markdown", ".txt", ".html", ".htm", ".xml", ".svg", ".json", ".yaml",
    ".yml", ".feature", ".py", ".sh", ".js", ".mjs", ".cjs", ".ts", ".tsx",
    ".jsx", ".css", ".csv", ".ipynb",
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


def has_chat_link(text: str) -> bool:
    return CHAT_LINK.search(unescape(unquote(unescape(text))).replace(r"\/", "/")) is not None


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
