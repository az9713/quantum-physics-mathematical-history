"""Browser and print acceptance checks for the current C49 HTML draft."""
from __future__ import annotations
import json
from pathlib import Path
from playwright.sync_api import sync_playwright
import fitz

ROOT = Path(__file__).resolve().parents[2]
HTML = ROOT / "book" / "chapters" / "ch49.html"
REPORT = ROOT / "book" / "research" / "ch49-browser-validation.json"
PDF = ROOT / "book" / "research" / "ch49-print-check.pdf"
URL = HTML.as_uri()
errors: list[str] = []
checks: dict[str, object] = {}

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1440, "height": 1000}, device_scale_factor=1)
    page.on("pageerror", lambda exc: errors.append(str(exc)))
    page.goto(URL, wait_until="load")
    page.evaluate("() => MathJax.startup.promise")
    page.wait_for_timeout(150)
    for width, label in ((1440, "desktop"), (390, "mobile")):
        page.set_viewport_size({"width": width, "height": 1000})
        page.evaluate("() => MathJax.startup.promise")
        page.wait_for_timeout(100)
        metrics = page.evaluate("""() => ({
          viewport: innerWidth,
          documentWidth: document.documentElement.scrollWidth,
          math: document.querySelectorAll('mjx-container').length,
          mathErrors: document.querySelectorAll('mjx-merror').length,
          brokenImages: [...document.images].filter(i => !i.complete || i.naturalWidth === 0).map(i => i.currentSrc),
          figureSource: document.querySelector('#figure-parity img')?.currentSrc,
          figureNaturalWidth: document.querySelector('#figure-parity img')?.naturalWidth,
          mathErrorNodes: document.querySelectorAll('mjx-merror,.mjx-error').length,
          sections: document.querySelectorAll('h2').length,
          solutions: document.querySelectorAll('details.solution').length,
          localOverflow: [...document.querySelectorAll('mjx-container')].filter(e => e.getBoundingClientRect().right > innerWidth + 1).length
        })""")
        checks[label] = metrics
        if metrics["documentWidth"] != width or metrics["mathErrors"] or metrics["mathErrorNodes"] or metrics["brokenImages"]:
            errors.append(f"{label} metrics failed: {metrics}")
        page.screenshot(path=str(ROOT / "book" / "research" / f"ch49-opening-{width}.png"), full_page=False)
        page.locator("#figure-parity").screenshot(path=str(ROOT / "book" / "research" / f"ch49-figure-preview-{width}.png"))
        if width == 1440:
            page.locator("#figure-parity").screenshot(path=str(ROOT / "book" / "research" / "ch49-figure-preview.png"))

    for width in (1440, 390):
        page.set_viewport_size({"width": width, "height": 1000})
        page.locator("#neutrino").scroll_into_view_if_needed()
        page.screenshot(path=str(ROOT / "book" / "research" / f"ch49-neutrino-{width}.png"), full_page=False)

    states = [True, False, True, False, True, False]
    page.evaluate("states => document.querySelectorAll('details.solution').forEach((d,i) => d.open=states[i])", states)
    page.evaluate("() => window.dispatchEvent(new Event('beforeprint'))")
    before = page.locator("details.solution[open]").count()
    # Print in the A4-width viewport after screen-size checks. Keeping a
    # narrow 390px viewport here can create a spurious trailing blank page.
    page.set_viewport_size({"width": 1440, "height": 1000})
    page.emulate_media(media="print")
    page.pdf(path=str(PDF), format="A4", margin={"top": "12mm", "bottom": "12mm", "left": "10mm", "right": "10mm"}, print_background=True)
    page.emulate_media(media="screen")
    after = page.locator("details.solution").evaluate_all("xs => xs.map(x => x.open)")
    checks["print"] = {"beforeprint_open": before, "restored_states": after}
    browser.close()

with fitz.open(PDF) as doc:
    text = " ".join(page.get_text() for page in doc)
    normalized = " ".join(text.split())
    required = [
        "Under parity,",
        "In the forward hemisphere",
        "same nuisance-factor product times",
        "The sum in (49.10) is",
        "For two spin-zero pseudoscalar pions",
        "Parity keeps spin fixed",
    ]
    present = {needle: needle in normalized for needle in required}
    checks["pdf"] = {"format": "A4", "margins_mm": {"top": 12, "bottom": 12, "left": 10, "right": 10}, "pages": len(doc), "bytes": PDF.stat().st_size, "solution_text_present": present, "last_page_text_chars": len(doc[-1].get_text().strip()) if doc else 0}
    if not all(present.values()): errors.append(f"missing solution prose from PDF: {present}")
    if len(doc) and not doc[-1].get_text().strip(): errors.append("trailing blank page in actual print PDF")

checks["page_errors"] = errors
REPORT.write_text(json.dumps(checks, indent=2) + "\n", encoding="utf-8")
print(json.dumps(checks, indent=2))
if errors or checks["print"]["beforeprint_open"] != 6 or checks["print"]["restored_states"] != [True, False, True, False, True, False]:
    raise SystemExit(1)
