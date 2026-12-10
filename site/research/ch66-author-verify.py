"""Static, chapter-local checks for the C66 HTML and generated figure assets."""
from __future__ import annotations

from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parents[2]
HTML = ROOT / "book" / "chapters" / "ch66.html"
MANIFEST = ROOT / "book" / "research" / "ch66-figure-manifest.json"


class LinksAndIds(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.ids: list[str] = []
        self.local_paths: list[str] = []
        self.fragments: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        a = dict(attrs)
        if a.get("id"):
            self.ids.append(a["id"] or "")
        for key in ("src", "href"):
            val = a.get(key)
            if not val:
                continue
            if val.startswith("#"):
                self.fragments.append(val[1:])
            elif not re.match(r"^(?:[a-z]+:|//)", val, re.I):
                self.local_paths.append(val.split("#", 1)[0])


text = HTML.read_text(encoding="utf-8")
math_source = re.sub(r"<script\b.*?</script>", "", text, flags=re.I | re.S)
parser = LinksAndIds()
parser.feed(text)
dupes = sorted(k for k, n in Counter(parser.ids).items() if n > 1)
missing_fragments = sorted(set(parser.fragments) - set(parser.ids))
missing_paths = sorted({p for p in parser.local_paths if not (HTML.parent / p).resolve().exists()})
controls = sorted(set(b for b in HTML.read_bytes() if b < 32 and b not in (9, 10, 13)))
literal_backslash_newline_before_tag = text.count("\\n<")
inline_open = len(re.findall(r"\\\(", math_source))
inline_close = len(re.findall(r"\\\)", math_source))
display_open = len(re.findall(r"\\\[", math_source))
display_close = len(re.findall(r"\\\]", math_source))
math_chunks = re.findall(r"\\\[(.*?)\\\]", math_source, flags=re.S) + re.findall(r"\\\((.*?)\\\)", math_source, flags=re.S)
unescaped_html_angles_in_math = sum(bool(re.search(r"(?<!&)(?<!\\)<", chunk)) for chunk in math_chunks)
equation_numbers = [int(n) for n in re.findall(r"\\tag\{66\.(\d+)\}", math_source)]
solutions = text.count("<details>")
manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))

result = {
    "chapter": "C66",
    "html": str(HTML.relative_to(ROOT)),
    "duplicate_ids": dupes,
    "missing_local_paths": missing_paths,
    "missing_fragments": missing_fragments,
    "nonwhitespace_control_bytes": controls,
    "literal_backslash_n_before_html_tag": literal_backslash_newline_before_tag,
    "inline_delimiter_counts": [inline_open, inline_close],
    "display_delimiter_counts": [display_open, display_close],
    "math_expressions_with_unescaped_html_angle": unescaped_html_angles_in_math,
    "numbered_equations": equation_numbers,
    "solution_details": solutions,
    "figure_manifest_chapter": manifest.get("chapter"),
    "figure_generator_and_assets_exist": all(
        (ROOT / p).exists()
        for p in (manifest.get("generator", ""), manifest.get("svg", ""), manifest.get("data", ""))
    ),
}
result["pass"] = not any((dupes, missing_fragments, missing_paths, controls, literal_backslash_newline_before_tag, unescaped_html_angles_in_math)) and inline_open == inline_close and display_open == display_close and equation_numbers == list(range(1, 19)) and solutions == 5 and result["figure_generator_and_assets_exist"]
print(json.dumps(result, indent=2))
if not result["pass"]:
    raise SystemExit(1)
