"""C18 HTML/MathJax/link/viewport/print and SVG geometry author checks."""
from pathlib import Path
import json
import re
import hashlib
from html.parser import HTMLParser
from urllib.parse import unquote, urlsplit
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / "chapters/ch18.html"
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"


class Parser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.links = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        for key in ("href", "src"):
            if key in attrs:
                self.links.append(attrs[key])


source = TARGET.read_text(encoding="utf-8")
parser = Parser()
parser.feed(source)
assert len(parser.ids) == len(set(parser.ids)), "Duplicate IDs"
assert source.count(r"\(") == source.count(r"\)")
assert source.count(r"\[") == source.count(r"\]")
text_source = re.sub(r"<script\b[^>]*>.*?</script>", "", source, flags=re.S)
segments = re.findall(r"\\\((.*?)\\\)|\\\[(.*?)\\\]", text_source, re.S)
for inline, display in segments:
    tex = inline or display
    assert tex.count("{") == tex.count("}"), tex
    assert "<" not in tex and ">" not in tex, tex
    assert not any(ord(c) < 32 and c not in "\n\r" for c in tex), tex
tags = re.findall(r"\\tag\{18\.(\d+)\}", source)
assert list(map(int, tags)) == list(range(1, 41)), tags
checked_links = 0
for link in parser.links:
    split = urlsplit(link)
    if split.scheme or split.netloc:
        continue
    dest = (TARGET.parent / unquote(split.path)).resolve() if split.path else TARGET
    assert dest.exists(), link
    if split.fragment and dest.suffix == ".html":
        dest_parser = Parser()
        dest_parser.feed(dest.read_text(encoding="utf-8"))
        assert unquote(split.fragment) in dest_parser.ids, link
    checked_links += 1
report = {"manuscript_sha256": hashlib.sha256(TARGET.read_bytes()).hexdigest(),
          "math_segments": len(segments), "unique_ids": len(parser.ids),
          "numbered_equations": len(tags), "checked_local_links": checked_links,
          "viewports": [], "external_svg_geometry": []}
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=CHROME, headless=True)
    report["browser_version"] = browser.version
    page = browser.new_page(viewport={"width": 1440, "height": 1000})
    console_errors = []
    page.on("pageerror", lambda error: console_errors.append(str(error)))
    page.goto(TARGET.as_uri(), wait_until="load")
    page.evaluate("() => MathJax.startup.promise.then(() => undefined)")
    for width in [1440, 390]:
        page.set_viewport_size({"width": width, "height": 1000})
        page.evaluate("scrollTo(0,0)")
        report["viewports"].append(page.evaluate("""() => ({
          width: innerWidth,
          math: document.querySelectorAll('mjx-container').length,
          mathErrors: document.querySelectorAll('mjx-merror').length,
          pageOverflow: document.documentElement.scrollWidth > innerWidth + 1,
          imagesLoaded: [...document.images].every(i => i.complete && i.naturalWidth),
          figurePrefix: getComputedStyle(document.querySelector('figcaption'),'::before').content
        })"""))
        page.screenshot(path=str(ROOT / f"research/ch18-opening-{width}.png"))
        for i, figure in enumerate(page.locator("figure").all(), start=1):
            figure.screenshot(path=str(ROOT / f"research/ch18-figure-{i}-{width}.png"))
            if width == 390:
                figure.locator("a").first.evaluate("(el) => el.scrollLeft = el.scrollWidth")
                figure.screenshot(path=str(ROOT / f"research/ch18-figure-{i}-390-right.png"))
                figure.locator("a").first.evaluate("(el) => el.scrollLeft = 0")
    page.set_viewport_size({"width": 1440, "height": 1000})
    # Check that printing opens all solutions and restores a mixed open state.
    page.locator(".problem details").first.evaluate("el => el.open = true")
    before = page.locator(".problem details").evaluate_all("els => els.map(e => e.open)")
    page.evaluate("""() => {
      window.addEventListener('beforeprint', () => {
        window.ch18PrintedOpen = document.querySelectorAll('.problem details[open]').length;
      });
    }""")
    page.pdf(path=str(ROOT / "research/ch18-print-check.pdf"), format="A4")
    after = page.locator(".problem details").evaluate_all("els => els.map(e => e.open)")
    assert page.evaluate("window.ch18PrintedOpen") == 5
    assert before == after
    report["print_open_restore"] = {"open_at_print": 5, "before": before, "after": after}
    report["page_errors"] = console_errors
    for name in ["ch18-gaussians.svg", "ch18-aperture.svg"]:
        page.goto((ROOT / "figures" / name).as_uri())
        result = page.evaluate("""() => {
          const s = document.documentElement;
          const vb = s.viewBox.baseVal, b = s.getBBox();
          return {viewBox:[vb.x,vb.y,vb.width,vb.height],
            content:[b.x,b.y,b.width,b.height],
            clipped:b.x < vb.x-1 || b.y < vb.y-1 ||
              b.x+b.width > vb.x+vb.width+1 ||
              b.y+b.height > vb.y+vb.height+1};
        }""")
        result["file"] = name
        report["external_svg_geometry"].append(result)
    browser.close()
assert not console_errors
assert all(v["math"] > 200 and not v["mathErrors"] and not v["pageOverflow"]
           and v["imagesLoaded"] for v in report["viewports"])
assert not any(v["clipped"] for v in report["external_svg_geometry"])
(ROOT / "research/ch18-validation.json").write_text(
    json.dumps(report, indent=2) + "\n", encoding="utf-8")
print(json.dumps(report, indent=2))
