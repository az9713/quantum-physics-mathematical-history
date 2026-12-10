"""Author presentation/static checks, not independent mathematical acceptance."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import unquote, urlsplit
import hashlib
import json
import re

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / "chapters/ch26.html"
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
text_source = re.sub(r"<script\b[^>]*>.*?</script>", "", source, flags=re.S)
assert text_source.count(r"\(") == text_source.count(r"\)")
assert text_source.count(r"\[") == text_source.count(r"\]")
segments = re.findall(r"\\\((.*?)\\\)|\\\[(.*?)\\\]", text_source, re.S)
for inline, display in segments:
    tex = inline or display
    assert tex.count("{") == tex.count("}"), tex
    assert "<" not in tex and ">" not in tex, tex
    assert not any(ord(c) < 32 and c not in "\n\r" for c in tex), tex
    assert len(re.findall(r"\\begin\{", tex)) == len(re.findall(r"\\end\{", tex))
tags = re.findall(r"\\tag\{26\.(\d+)\}", source)
assert list(map(int, tags)) == list(range(1, 39)), tags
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
        result = page.evaluate("""() => ({
          width: innerWidth,
          math: document.querySelectorAll('mjx-container').length,
          mathErrors: document.querySelectorAll('mjx-merror').length,
          pageOverflow: document.documentElement.scrollWidth > innerWidth + 1,
          imagesLoaded: [...document.images].every(i => i.complete && i.naturalWidth),
          figureCount: document.querySelectorAll('figure').length,
          figurePrefix: getComputedStyle(document.querySelector('figcaption'),'::before').content
        })""")
        report["viewports"].append(result)
        for i, figure in enumerate(page.locator("figure").all(), start=1):
            figure.screenshot(path=str(ROOT / f"research/ch26-figure-{i}-{width}.png"))
            if width == 390:
                figure.evaluate("(el) => el.scrollLeft = el.scrollWidth")
                figure.screenshot(path=str(ROOT / f"research/ch26-figure-{i}-390-right.png"))
                figure.evaluate("(el) => el.scrollLeft = 0")
        page.evaluate("scrollTo(0,0)")
        page.screenshot(path=str(ROOT / f"research/ch26-opening-{width}.png"))
    # Test both closed and open states, then exact print-state restoration.
    page.set_viewport_size({"width": 1440, "height": 1000})
    page.locator(".problem details").nth(1).evaluate("(d) => d.open = true")
    before = page.locator(".problem details").evaluate_all("(ds) => ds.map(d=>d.open)")
    page.evaluate("""() => {
      window.addEventListener('beforeprint', () => {
        window.ch26PrintedOpen = document.querySelectorAll('.problem details[open]').length;
      });
    }""")
    page.set_viewport_size({"width": 794, "height": 1123})
    page.emulate_media(media="print")
    report["print_display_overflow"] = page.evaluate("""() =>
      [...document.querySelectorAll('mjx-container[display="true"]')]
      .filter(e => e.scrollWidth > e.clientWidth + 2)
      .map(e => ({width:e.clientWidth, content:e.scrollWidth,
        equation:e.querySelector('[id^="mjx-eqn"]')?.id || null}))""")
    assert not report["print_display_overflow"]
    page.pdf(path=str(ROOT / "research/ch26-print-check.pdf"), format="A4")
    page.emulate_media(media="screen")
    after = page.locator(".problem details").evaluate_all("(ds) => ds.map(d=>d.open)")
    assert page.evaluate("window.ch26PrintedOpen") == 6
    assert before == after
    report["print_open_restore"] = {"open_at_print": 6,
                                     "before": before, "after": after}
    report["page_errors"] = console_errors
    for name in ["ch26-scales.svg", "ch26-franck-condon.svg",
                 "ch26-crossing.svg", "ch26-phase.svg"]:
        page.goto((ROOT / "figures" / name).as_uri())
        result = page.evaluate("""() => {
          const s = document.documentElement;
          const vb = s.viewBox.baseVal, b = s.getBBox();
          const bad = [...s.querySelectorAll('text')].filter(x => {
            const r=x.getBBox();
            return !Number.isFinite(r.x+r.y+r.width+r.height);
          });
          return {viewBox:[vb.x,vb.y,vb.width,vb.height],
            content:[b.x,b.y,b.width,b.height],
            nonfiniteLabels:bad.length,
            clipped:b.x < vb.x-1 || b.y < vb.y-1 ||
              b.x+b.width > vb.x+vb.width+1 ||
              b.y+b.height > vb.y+vb.height+1};
        }""")
        result["file"] = name
        report["external_svg_geometry"].append(result)
        page.screenshot(path=str(ROOT / f"research/{name[:-4]}-standalone.png"))
    browser.close()
assert not console_errors
assert all(v["math"] > 350 and not v["mathErrors"] and not v["pageOverflow"]
           and v["imagesLoaded"] for v in report["viewports"])
assert not any(v["clipped"] or v["nonfiniteLabels"]
               for v in report["external_svg_geometry"])
(ROOT / "research/ch26-validation.json").write_text(
    json.dumps(report, indent=2) + "\n", encoding="utf-8")
print(json.dumps(report, indent=2))
