"""Author-side structural and browser checks for Chapter 8."""
import json
from pathlib import Path
import re

from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / "chapters" / "ch08.html"
OUT = ROOT / "research"
source = PAGE.read_text(encoding="utf-8")
soup = BeautifulSoup(source, "html.parser")
ids = [tag["id"] for tag in soup.select("[id]")]
assert len(ids) == len(set(ids)), "Duplicate HTML IDs"
tags = re.findall(r"\\tag\{([^}]+)\}", source)
assert tags == [f"8.{i}" for i in range(1, 47)]
for delimiter in ("(", "["):
    ending = ")" if delimiter == "(" else "]"
    assert source.count("\\" + delimiter) == source.count("\\" + ending)
for link in soup.select("[href], [src]"):
    target = link.get("href", link.get("src", ""))
    if target.startswith(("https://", "http://")):
        continue
    path, _, anchor = target.partition("#")
    destination = (PAGE.parent / path).resolve() if path else PAGE
    assert destination.exists(), str(destination)
    if anchor and destination.suffix == ".html":
        other = BeautifulSoup(destination.read_text(encoding="utf-8"), "html.parser")
        assert other.find(id=anchor), target

chrome_candidates = [
    Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
    Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
    Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe")
]
chrome = next((p for p in chrome_candidates if p.exists()), None)
result = {"structural": {"ids": len(ids), "numbered_equations": len(tags),
                         "local_links_and_assets": "all resolved"}, "browser": {}}
with sync_playwright() as playwright:
    options = {"headless": True}
    if chrome:
        options["executable_path"] = str(chrome)
    browser = playwright.chromium.launch(**options)
    for label, width in [("desktop", 1200), ("mobile", 390)]:
        page = browser.new_page(viewport={"width": width, "height": 940},
                                device_scale_factor=1)
        errors = []
        page.on("pageerror", lambda exc: errors.append(str(exc)))
        page.goto(PAGE.as_uri(), wait_until="load")
        page.wait_for_function("window.MathJax && MathJax.startup && MathJax.startup.promise")
        page.evaluate("async () => { await MathJax.startup.promise; await document.fonts.ready; }")
        stats = page.evaluate("""() => ({
            containers: document.querySelectorAll('mjx-container').length,
            math_errors: document.querySelectorAll('mjx-merror, [data-mjx-error]').length,
            body_width: document.body.scrollWidth,
            viewport: innerWidth,
            missing_images: [...document.images].filter(i => !i.complete || !i.naturalWidth).length,
            solutions: document.querySelectorAll('.problem details').length,
            figure_prefix: getComputedStyle(document.querySelector('figcaption'), ':before').content
        })""")
        stats["page_errors"] = errors
        stats["wide_math"] = page.evaluate("""() => {
            const wide = [...document.querySelectorAll('mjx-container')]
                .filter(e => e.scrollWidth > e.clientWidth + 2 && e.clientWidth > 0);
            return wide.map(e => {
                e.scrollLeft = e.scrollWidth;
                const reachable = e.scrollLeft > 0;
                e.scrollLeft = 0;
                return {display:e.getAttribute('display'), reachable,
                    overflow:getComputedStyle(e).overflowX};
            });
        }""")
        assert stats["containers"] > 200, stats
        assert stats["math_errors"] == 0 and stats["missing_images"] == 0, stats
        assert stats["body_width"] <= width + 1, stats
        assert not errors, errors
        assert all(e["reachable"] for e in stats["wide_math"])
        page.screenshot(path=str(OUT / f"ch08-{label}-opening.png"))
        if label == "desktop":
            for index, fig in enumerate(page.locator("figure").all(), 1):
                fig.screenshot(path=str(OUT / f"ch08-figure{index}-render.png"))
            page.locator("#boost-theorem").screenshot(
                path=str(OUT / "ch08-boost-render.png"))
        page.emulate_media(media="print")
        page.evaluate("dispatchEvent(new Event('beforeprint'))")
        stats["print_open_solutions"] = page.locator(".problem details[open]").count()
        assert stats["print_open_solutions"] == stats["solutions"]
        result["browser"][label] = stats
        page.close()
    result["svg"] = {}
    for filename in ("ch08-frames.svg", "ch08-clocks.svg"):
        page = browser.new_page(viewport={"width": 1000, "height": 700})
        page.goto((ROOT / "figures" / filename).as_uri())
        info = page.evaluate("""() => {
            const svg = document.querySelector('svg');
            const box = svg.viewBox.baseVal;
            return [...svg.querySelectorAll('text,line,polyline,circle')].map(e => {
                const b = e.getBBox();
                return {text: e.textContent, x:b.x, y:b.y, w:b.width, h:b.height};
            }).filter(b => b.x < 0 || b.y < 0 || b.x+b.w > box.width || b.y+b.h > box.height);
        }""")
        assert not info, info
        result["svg"][filename] = {"out_of_viewbox_elements": info}
        page.close()
    browser.close()
(OUT / "ch08-validation.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
print(json.dumps(result, indent=2))
