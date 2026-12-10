from pathlib import Path
import re
import markdown

chapter = Path("book/chapters/ch01-s01.html")
note = Path("book/research/corpus-planck-luna-1915-second-dpg-reconstruction.md")
html = chapter.read_bytes().decode("utf-8")
nav_pattern = r"<!-- CHAPTER-NAV:[^:]+:BEGIN -->.*?<!-- CHAPTER-NAV:[^:]+:END -->"
nav_before = re.findall(nav_pattern, html, re.S)
assert len(nav_before) == 3, len(nav_before)

source = note.read_text(encoding="utf-8")
body = source[source.index("## I. Printed general construction"):]
body = re.sub(r"^(## )", "#### ", body, flags=re.M)
body = re.sub(r"^(### )", "##### ", body, flags=re.M)

# Python-Markdown treats TeX delimiter backslashes as escapes. Protect them
# before conversion, then restore the original delimiters verbatim.
math_tokens = []
def protect(match):
    math_tokens.append(match.group(0))
    return f"CODExMATHTOKEN{len(math_tokens)-1}xEND"
body = re.sub(r"\\\[.*?\\\]|\\\(.*?\\\)", protect, body, flags=re.S)
rendered = markdown.markdown(body, extensions=["tables", "sane_lists", "fenced_code"])
for index, token in enumerate(math_tokens):
    rendered = rendered.replace(f"CODExMATHTOKEN{index}xEND", token)

status_old = "while the second communication’s full equations and the Academy paper’s equations (12)–(15) remain open."
status_new = "while the second communication’s equations (28)–(69) now have a bounded reconstruction below; the Academy paper’s equations (12)–(15) remain open."
if status_old in html:
    assert html.count(status_old) == 1
    html = html.replace(status_old, status_new)

intro_old = "Its full general derivation, particularly equations (28)–(69), is not yet reconstructed here."
intro_new = "A source-mapped reconstruction of equations (28)–(69), with explicit hypotheses and proof limits, follows in the expandable section below; its mathematical core has a bounded independent review."
if intro_old in html:
    assert html.count(intro_old) == 1
    html = html.replace(intro_old, intro_new)

open_old = "(3) complete the 1915 source work: reconstruct the second DPG communication equations (28)–(69), finish Academy equations (12)–(15) and the exact boundary normalization, and inspect the separate rotating-dipole paper; the bounded first-paper oscillator and Academy line derivations above do not close these obligations;"
open_new = "(3) complete remaining 1915 source work: finish Academy equations (12)–(15) and the exact boundary normalization, inspect the separate rotating-dipole paper, complete diplomatic collation of the second DPG communication, and prove or delimit existence and uniqueness for its general boundary families; its equations (28)–(69) now have a bounded reconstruction and independent mathematical review below;"
if open_old in html:
    assert html.count(open_old) == 1
    html = html.replace(open_old, open_new)

details_open = '<details class="proof" id="second-dpg-reconstruction"><summary>Full bounded reconstruction: the 1915 second DPG communication, equations (28)–(69)</summary>'
intro = ("<p>The author’s equation map and derivation are also available as a <a href=\"../research/corpus-planck-luna-1915-second-dpg-reconstruction.md\">standalone reconstruction note</a>. The original page images pp.438–451 were visually inspected in the existing Harvard-attributed Google Books viewer. The mathematical derivation received a bounded independent review; the exact reviewed note version and reviewer source-inspection limits are recorded in the <a href=\"../reviews/corpus-planck-1915-second-dpg-terra-review.md\">review report</a>. This does not certify complete source collation or global existence and uniqueness.</p>")
block = details_open + intro + rendered + "</details>"
existing = re.search(r'<details class="proof" id="second-dpg-reconstruction">.*?</details>', html, re.S)
if existing:
    html = html[:existing.start()] + block + html[existing.end():]
else:
    marker = "</p>\n<div class=\"proof\"><strong>First DPG communication: oscillator mean, reconstructed from its phase area.</strong>"
    assert html.count(marker) == 1
    html = html.replace(marker, "</p>\n" + block + "\n<div class=\"proof\"><strong>First DPG communication: oscillator mean, reconstructed from its phase area.</strong>")

nav_after = re.findall(nav_pattern, html, re.S)
assert nav_after == nav_before, "Marked navigation bytes changed"
assert html.count("\\[") == html.count("\\]")
assert html.count("\\(") == html.count("\\)")
assert html.count(details_open) == 1
chapter.write_bytes(html.encode("utf-8"))
print(f"protected_math={len(math_tokens)} nav_blocks={len(nav_after)}")
