"""C22 presentation check: actual MathJax, local links, print state, screenshots."""
from pathlib import Path
import json
from urllib.parse import unquote, urlsplit
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
CHAPTER = ROOT / "chapters" / "ch22.html"
REPORT = ROOT / "research" / "ch22-presentation-check.json"
html = CHAPTER.read_text(encoding="utf-8")
soup = BeautifulSoup(html, "html.parser")
broken = []
for tag in soup.find_all(["a", "img", "script", "link"]):
    raw = tag.get("href") or tag.get("src")
    if not raw or urlsplit(raw).scheme:
        continue
    path, _, anchor = raw.partition("#")
    target = CHAPTER.parent / unquote(path) if path else CHAPTER
    if not target.exists():
        broken.append(raw)
    elif anchor and target.suffix == ".html":
        target_soup = BeautifulSoup(target.read_text(encoding="utf-8"), "html.parser")
        if target_soup.find(id=anchor) is None:
            broken.append(raw)
report = {"local_links_broken": broken, "viewports": []}
with sync_playwright() as pw:
    browser = pw.chromium.launch()
    for width in [1440, 390]:
        page = browser.new_page(viewport={"width": width, "height": 1000})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(CHAPTER.as_uri(), wait_until="load")
        page.wait_for_function("window.MathJax && MathJax.startup && MathJax.startup.promise")
        page.evaluate("async () => { await MathJax.startup.promise; await document.fonts.ready; }")
        data = page.evaluate("""() => ({
            width: innerWidth, documentWidth: document.documentElement.scrollWidth,
            mathCount: document.querySelectorAll('mjx-container').length,
            mathErrors: [...document.querySelectorAll('mjx-merror')].map(e=>e.textContent),
            failedImages: [...document.images].filter(i=>!i.complete||!i.naturalWidth).map(i=>i.src),
            headings: [...document.querySelectorAll('h2,h3')].filter(e=>!e.id).map(e=>e.textContent),
            details: [...document.querySelectorAll('.problem details')].map(e=>e.open)
        })""")
        page.screenshot(path=str(ROOT / "research" / f"ch22-desktop-{width}.png"))
        page.locator("#fixed-density").scroll_into_view_if_needed()
        page.screenshot(path=str(ROOT / "research" / f"ch22-math-{width}.png"))
        page.locator("#fig-eos").scroll_into_view_if_needed()
        page.screenshot(path=str(ROOT / "research" / f"ch22-figure-{width}.png"))
        data["pageErrors"] = errors
        data["print"] = page.evaluate("""() => {
            const ds=[...document.querySelectorAll('.problem details')];
            ds[0].open=true;const before=ds.map(d=>d.open);
            dispatchEvent(new Event('beforeprint'));
            const expanded=ds.every(d=>d.open);
            dispatchEvent(new Event('afterprint'));
            return {expanded,restored:ds.every((d,i)=>d.open===before[i]),count:ds.length};
        }""")
        if width == 1440:
            page.emulate_media(media="print")
            page.evaluate("dispatchEvent(new Event('beforeprint'))")
            page.pdf(path=str(ROOT / "research" / "ch22-print.pdf"), format="A4",
                     print_background=False, margin={"top": "15mm", "bottom": "15mm",
                                                     "left": "15mm", "right": "15mm"})
            page.evaluate("dispatchEvent(new Event('afterprint'))")
        report["viewports"].append(data)
        assert data["documentWidth"] <= width
        assert not data["mathErrors"] and not data["failedImages"] and not errors
        assert data["mathCount"] > 200
        assert data["print"]["expanded"] and data["print"]["restored"]
        page.close()
    browser.close()
REPORT.write_text(json.dumps(report, indent=2), encoding="utf-8")
print(json.dumps(report, indent=2))
assert not broken
