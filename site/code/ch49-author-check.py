"""Static source and link checks for the Chapter 49 author draft."""
from __future__ import annotations

from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
HTML = ROOT / "book" / "chapters" / "ch49.html"
source = HTML.read_text(encoding="utf-8-sig")


class Scan(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.ids: list[str] = []
        self.hrefs: list[str] = []
        self.srcs: list[str] = []
        self.tags: Counter[str] = Counter()
        self.errors: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.tags[tag] += 1
        a = dict(attrs)
        if a.get("id"):
            self.ids.append(a["id"] or "")
        if a.get("href"):
            self.hrefs.append(a["href"] or "")
        if a.get("src"):
            self.srcs.append(a["src"] or "")

    def error(self, message: str) -> None:
        self.errors.append(message)


scan = Scan()
scan.feed(source)
scan.close()
dupes = sorted(k for k, n in Counter(scan.ids).items() if n > 1)
broken: list[str] = []
for value in [*scan.hrefs, *scan.srcs]:
    if value.startswith(("https://", "http://", "mailto:", "data:")):
        continue
    path, _, fragment = value.partition("#")
    target = (HTML.parent / path).resolve() if path else HTML
    if path and not target.is_file():
        broken.append(value)
    elif fragment and target == HTML and fragment not in scan.ids:
        broken.append(value)

math_spans: list[str] = []
for left, right in ((r"\(", r"\)"), (r"\[", r"\]")):
    pos = 0
    while True:
        start = source.find(left, pos)
        if start < 0:
            break
        end = source.find(right, start + len(left))
        if end < 0:
            raise SystemExit(f"unclosed math delimiter {left} at byte {start}")
        math_spans.append(source[start + len(left):end])
        pos = end + len(right)
raw_lt = [m.start() for span in math_spans for m in re.finditer(r"(?<!&)<", span)]
if raw_lt:
    raise SystemExit(f"raw '<' appears in {len(raw_lt)} MathJax spans")

required = [
    "../book.css",
    "../vendor/mathjax-3.2.2-tex-mml-svg.js",
    "../figures/ch49-parity.svg",
    "../sources/primary/ch49-lee-yang-1956.pdf",
]
missing_refs = [item for item in required if item not in source]
report = {
    "file": str(HTML.relative_to(ROOT)).replace("\\", "/"),
    "bytes": HTML.stat().st_size,
    "sections_h2": scan.tags["h2"],
    "math_spans": len(math_spans),
    "details_solutions": scan.tags["details"],
    "unique_ids": len(scan.ids),
    "duplicate_ids": dupes,
    "broken_local_links": broken,
    "html_parser_errors": scan.errors,
    "required_refs_absent_from_prose": missing_refs,
    "unescaped_less_than_in_math": len(raw_lt),
}
print(report)
if dupes or broken or scan.errors or missing_refs or raw_lt:
    raise SystemExit(1)
