"""C37 author static/render/print checks. This is not independent review."""
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import hashlib
import json
import re

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / "chapters/ch37.html"


class Parser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.links = [], []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        for key in ("href", "src"):
            if key in attrs:
                self.links.append(attrs[key])


source = TARGET.read_text(encoding="utf-8-sig")
parser = Parser()
parser.feed(source)
assert len(parser.ids) == len(set(parser.ids)), Counter(parser.ids)
clean = re.sub(r"<script\b[^>]*>.*?</script>", "", source, flags=re.S)
assert clean.count(r"\(") == clean.count(r"\)")
assert clean.count(r"\[") == clean.count(r"\]")
segments = re.findall(r"\\\((.*?)\\\)|\\\[(.*?)\\\]", clean, re.S)
for inline, display in segments:
    tex = inline or display
    assert tex.count("{") == tex.count("}"), tex
    assert "<" not in tex and ">" not in tex, tex
    assert not any(ord(c) < 32 and c not in "\n\r" for c in tex), tex
tags = re.findall(r"\\tag\{37\.(\d+)\}", clean)
assert list(map(int, tags)) == list(range(1, 49)), tags
checked = 0
for link in parser.links:
    split = urlsplit(link)
    if split.scheme or split.netloc:
        continue
    dest = ((TARGET.parent / unquote(split.path)).resolve()
            if split.path else TARGET)
    assert dest.exists(), link
    if split.fragment and dest.suffix == ".html":
        other = Parser()
        other.feed(dest.read_text(encoding="utf-8-sig"))
        assert unquote(split.fragment) in other.ids, link
    checked += 1

report = {"author_only": True,
          "manuscript_sha256": hashlib.sha256(TARGET.read_bytes()).hexdigest(),
          "math_segments": len(segments), "equation_tags": len(tags),
          "local_links": checked, "unique_ids": len(parser.ids),
          "viewports": [], "svg_geometry": []}
with sync_playwright() as p:
    browser = p.chromium.launch(
        executable_path=r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        headless=True)
    report["browser_version"] = browser.version
    page = browser.new_page(viewport={"width": 1440, "height": 1000})
    errors = []
    failed = []
    page.on("pageerror", lambda err: errors.append(str(err)))
    page.on("requestfailed", lambda req: failed.append(req.url))
    page.goto(TARGET.as_uri(), wait_until="load")
    page.evaluate("() => MathJax.startup.promise.then(() => undefined)")
    for width in (1440, 390):
        page.set_viewport_size({"width": width, "height": 1000})
        report["viewports"].append(page.evaluate("""() => ({
            width: innerWidth,
            math: document.querySelectorAll('mjx-container').length,
            mathErrors: document.querySelectorAll('mjx-merror').length,
            pageOverflow: document.documentElement.scrollWidth > innerWidth + 1,
            documentWidth: document.documentElement.scrollWidth,
            imagesLoaded: [...document.images].every(i =>
                i.complete && i.naturalWidth),
            figurePrefix: getComputedStyle(document.querySelector('figcaption'),
                '::before').content
        })"""))
        page.evaluate("scrollTo(0,0)")
        page.screenshot(path=str(ROOT / f"research/ch37-opening-{width}.png"))
        for i, fig in enumerate(page.locator("figure").all(), 1):
            fig.screenshot(path=str(
                ROOT / f"research/ch37-figure-{i}-{width}.png"))
        for anchor in ("action-components", "quantum", "lattice-representation"):
            page.locator(f"#{anchor}").scroll_into_view_if_needed()
            page.screenshot(path=str(
                ROOT / f"research/ch37-{anchor}-{width}.png"))
    page.set_viewport_size({"width": 1440, "height": 1000})
    details = page.locator(".problem details")
    details.first.evaluate("el => el.open = true")
    before = details.evaluate_all("els => els.map(el => el.open)")
    page.evaluate("""() => addEventListener('beforeprint', () => {
        window.ch37AtPrint = [...document.querySelectorAll('.problem details')]
            .map(el => el.open);
    })""")
    page.pdf(path=str(ROOT / "research/ch37-print-check.pdf"), format="A4",
             print_background=False)
    at_print = page.evaluate("window.ch37AtPrint")
    after = details.evaluate_all("els => els.map(el => el.open)")
    assert len(at_print) == 6 and all(at_print)
    assert before == after
    report["print_states"] = {"before": before, "at_print": at_print,
                              "after": after}
    page.emulate_media(media="print")
    page.set_viewport_size({"width": 794, "height": 1123})
    report["print_math_page_overflows"] = page.evaluate("""() =>
        [...document.querySelectorAll('mjx-container > svg')]
        .map(e => e.getBoundingClientRect())
        .filter(r => r.left < -1 || r.right > innerWidth + 1)
        .map(r => ({left:r.left, right:r.right, width:r.width}))
    """)
    report["print_display"] = page.locator(".problem details > p").first.evaluate(
        "el => getComputedStyle(el).display")
    assert report["print_display"] != "none"
    page.emulate_media(media="screen")
    report["page_errors"] = errors
    report["failed_requests"] = failed
    for name in ("ch37-euler-intersection.svg", "ch37-euler-time.svg"):
        page.goto((ROOT / "figures" / name).as_uri())
        result = page.evaluate("""() => {
            const s=document.documentElement, v=s.viewBox.baseVal, b=s.getBBox();
            return {viewBox:[v.x,v.y,v.width,v.height],
                content:[b.x,b.y,b.width,b.height],
                clipped:b.x<v.x-1 || b.y<v.y-1 ||
                    b.x+b.width>v.x+v.width+1 ||
                    b.y+b.height>v.y+v.height+1};
        }""")
        result["file"] = name
        report["svg_geometry"].append(result)
    browser.close()
(ROOT / "research/ch37-validation.json").write_text(
    json.dumps(report, indent=2), encoding="utf-8")
print(json.dumps(report, indent=2))
assert not errors and not failed
assert not report["print_math_page_overflows"]
assert all(v["math"] > 450 and not v["mathErrors"]
           and not v["pageOverflow"] and v["imagesLoaded"]
           for v in report["viewports"])
assert not any(v["clipped"] for v in report["svg_geometry"])
