from pathlib import Path
import hashlib, json
import fitz
from playwright.sync_api import sync_playwright

root = Path.cwd()
html = root / "book/chapters/ch65-s01.html"
pdf = root / "book/reviews/ch65-s01-luna-print.pdf"
screens = root / "book/reviews"
expected = "1d9f6178877ba88ca91e1f66343e09d66c16e4167fc33bf20b1a952a21e48b2b"
actual = hashlib.sha256(html.read_bytes()).hexdigest()
assert actual == expected, (actual, expected)
results = {"html_sha256": actual, "viewports": {}}
with sync_playwright() as p:
    browser = p.chromium.launch()
    for width in (1440, 390):
        page = browser.new_page(viewport={"width": width, "height": 1000}, device_scale_factor=1)
        errors = []
        page.on("pageerror", lambda exc: errors.append(str(exc)))
        page.goto(html.as_uri())
        page.wait_for_function("window.MathJax && MathJax.startup && MathJax.startup.promise")
        page.evaluate("MathJax.startup.promise")
        result = page.evaluate("""() => ({
          scrollWidth: document.documentElement.scrollWidth,
          clientWidth: document.documentElement.clientWidth,
          math: document.querySelectorAll('mjx-container').length,
          mathErrors: [...document.querySelectorAll('mjx-merror,[data-mjx-error]')].map(x=>x.textContent),
          brokenImages: [...document.images].filter(x=>!x.complete || x.naturalWidth===0).map(x=>x.src),
          brokenAnchors: [...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.getElementById(a.hash.slice(1))).map(a=>a.hash),
          details: [...document.querySelectorAll('details')].map(d=>d.open)
        })""")
        assert result["scrollWidth"] <= result["clientWidth"], result
        assert result["mathErrors"] == [] and result["brokenImages"] == [] and result["brokenAnchors"] == [], result
        assert not errors, errors
        if width == 1440:
            page.screenshot(path=str(screens / "ch65-s01-luna-desktop.png"), full_page=True)
            initial = result["details"]
            page.evaluate("window.dispatchEvent(new Event('beforeprint'))")
            page.pdf(path=str(pdf), prefer_css_page_size=True, print_background=True)
            page.evaluate("window.dispatchEvent(new Event('afterprint'))")
            restored = page.locator("details").evaluate_all("es=>es.map(e=>e.open)")
            assert restored == initial, (initial, restored)
            results["print"] = {"pages": len(fitz.open(pdf)), "details_restored": restored}
        else:
            page.screenshot(path=str(screens / "ch65-s01-luna-mobile.png"), full_page=True)
        results["viewports"][str(width)] = result
        page.close()
    browser.close()
doc = fitz.open(pdf)
assert len(doc) == 7
for page in doc:
    for word in page.get_text("words"):
        assert word[0] >= 0 and word[1] >= 0 and word[2] <= page.rect.width and word[3] <= page.rect.height, word
results["print"].update({"pdf_sha256": hashlib.sha256(pdf.read_bytes()).hexdigest(), "pages_with_text": [len(x.get_text().strip()) > 50 for x in doc]})
out = root / "book/reviews/ch65-s01-luna-reader-results.json"
out.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
print(json.dumps(results, indent=2))
