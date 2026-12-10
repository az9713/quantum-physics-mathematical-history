"""C38 static and actual browser author checks. No independent acceptance."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import hashlib
import json
import re
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / "chapters" / "ch38.html"


class Parser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.links = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        self.links.extend(attrs[k] for k in ["href", "src"] if k in attrs)


source = TARGET.read_text(encoding="utf-8")
parser = Parser()
parser.feed(source)
assert len(parser.ids) == len(set(parser.ids))
clean = re.sub(r"<script\b[^>]*>.*?</script>", "", source, flags=re.S)
assert clean.count(r"\(") == clean.count(r"\)")
assert len(re.findall(r"(?<!\\)\\\[", clean)) == len(re.findall(r"(?<!\\)\\\]", clean))
segments = re.findall(r"\\\((.*?)\\\)|\\\[(.*?)\\\]", clean, re.S)
for inline, display in segments:
    tex = inline or display
    assert tex.count("{") == tex.count("}")
    assert "<" not in tex and ">" not in tex
    assert not any(ord(c) < 32 and c not in "\n\r" for c in tex)
tags = list(map(int, re.findall(r"\\tag\{38\.(\d+)\}", source)))
assert tags == list(range(1, 39)), tags
count = 0
for link in parser.links:
    parts = urlsplit(link)
    if parts.scheme or parts.netloc:
        continue
    dest = (TARGET.parent / unquote(parts.path)).resolve() if parts.path else TARGET
    assert dest.exists(), link
    if parts.fragment and dest.suffix == ".html":
        p = Parser()
        p.feed(dest.read_text(encoding="utf-8"))
        assert unquote(parts.fragment) in p.ids, link
    count += 1
report = {"status": "Author execution evidence; independent review state recorded separately in ch38-freeze.json",
          "sha256": hashlib.sha256(TARGET.read_bytes()).hexdigest(),
          "math_segments": len(segments), "equation_tags": len(tags),
          "local_links": count, "unique_ids": len(parser.ids),
          "viewports": [], "svg": []}
with sync_playwright() as p:
    browser = p.chromium.launch(
        executable_path=r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        headless=True)
    page = browser.new_page(viewport={"width": 1440, "height": 1000})
    errors = []
    failed_requests = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("requestfailed", lambda request: failed_requests.append(request.url))
    page.goto(TARGET.as_uri(), wait_until="load")
    page.evaluate("() => MathJax.startup.promise.then(() => undefined)")
    for width in [1440, 390]:
        page.set_viewport_size({"width": width, "height": 1000})
        result = page.evaluate("""() => ({width:innerWidth,
          math:document.querySelectorAll('mjx-container').length,
          errors:document.querySelectorAll('mjx-merror,[data-mml-node="merror"],[data-mjx-error]').length,
          overflow:document.documentElement.scrollWidth > innerWidth+1,
          images:[...document.images].every(i=>i.complete && i.naturalWidth),
          caption:getComputedStyle(document.querySelector('figcaption'),'::before').content
        })""")
        report["viewports"].append(result)
        page.evaluate("scrollTo(0,0)")
        page.screenshot(path=str(ROOT / f"research/ch38-opening-{width}.png"))
        for i, figure in enumerate(page.locator("figure").all(), 1):
            figure.screenshot(path=str(ROOT / f"research/ch38-figure-{i}-{width}.png"))
            if width == 390:
                figure.evaluate("el=>el.scrollLeft=el.scrollWidth")
                figure.screenshot(path=str(ROOT / f"research/ch38-figure-{i}-390-right.png"))
                figure.evaluate("el=>el.scrollLeft=0")
    page.set_viewport_size({"width": 794, "height": 1000})
    page.emulate_media(media="print")
    report["print_math_overflow"] = page.evaluate("""() =>
      [...document.querySelectorAll('mjx-container[display="true"]')]
       .filter(e=>e.scrollWidth>e.clientWidth+1).length""")
    assert report["print_math_overflow"] == 0
    # Verify restoration of a deliberately mixed original open/closed state.
    page.locator(".problem details").first.evaluate("el=>el.open=true")
    before = page.locator(".problem details").evaluate_all("els=>els.map(e=>e.open)")
    page.evaluate("""() => window.addEventListener('beforeprint',()=>{
      window.ch38PrintOpen=document.querySelectorAll('.problem details[open]').length;
    })""")
    page.pdf(path=str(ROOT / "research/ch38-print-check.pdf"), format="A4")
    after = page.locator(".problem details").evaluate_all("els=>els.map(e=>e.open)")
    assert before == after
    assert page.evaluate("window.ch38PrintOpen") == 6
    report["print"] = {"open_during": 6, "before": before, "after": after,
                       "original_state_restored": True}
    for name in ["ch38-time.svg", "ch38-spectrum.svg", "ch38-endpoint.svg", "ch38-original-shape.svg"]:
        page.goto((ROOT / "figures" / name).as_uri())
        data = page.evaluate("""() => {
          const s=document.documentElement,v=s.viewBox.baseVal,b=s.getBBox();
          return {viewBox:[v.x,v.y,v.width,v.height],
            content:[b.x,b.y,b.width,b.height],
            clipped:b.x<v.x-1 || b.y<v.y-1 ||
              b.x+b.width>v.x+v.width+1 || b.y+b.height>v.y+v.height+1};
        }""")
        data["file"] = name
        report["svg"].append(data)
    report["page_errors"] = errors
    report["failed_requests"] = failed_requests
    report["browser"] = browser.version
    browser.close()
assert not errors
assert not failed_requests
assert all(x["math"] > 200 and x["errors"] == 0 and not x["overflow"]
           and x["images"] for x in report["viewports"])
assert not any(x["clipped"] for x in report["svg"])
(ROOT / "research" / "ch38-validation.json").write_text(
    json.dumps(report, indent=2), encoding="utf-8")
print(json.dumps(report, indent=2))
