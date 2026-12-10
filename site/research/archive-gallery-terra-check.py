"""Check links, image loading, responsive layout and A4 print for archive-gallery.html."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

import fitz
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright

ROOT = Path(r"workspace")
HTML = ROOT / "book/archive-gallery.html"
OUT = ROOT / "book/research"
URL = "[local-preview]/book/archive-gallery.html"
RESULT = OUT / "archive-gallery-terra-check.json"
PDF = OUT / "archive-gallery-terra-print-a4.pdf"


def local_targets() -> list[dict]:
    soup = BeautifulSoup(HTML.read_text(encoding="utf-8"), "html.parser")
    out = []
    for link in soup.find_all("a", href=True):
        href = link["href"]
        if href.startswith(("http:", "https:", "mailto:", "#")):
            continue
        relative, _, fragment = href.partition("#")
        path = (HTML.parent / relative).resolve()
        item = {"href": href, "exists": path.exists()}
        if fragment and path.exists():
            item["fragment_exists"] = fragment in {
                node.get("id") for node in BeautifulSoup(path.read_text(encoding="utf-8"), "html.parser").find_all(id=True)
            }
        out.append(item)
    return out


results: dict = {
    "html_sha256": hashlib.sha256(HTML.read_bytes()).hexdigest(),
    "local_targets": local_targets(),
}
with sync_playwright() as playwright:
    browser = playwright.chromium.launch(
        executable_path=r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        headless=True,
        args=["--no-sandbox"],
    )
    page = browser.new_page(viewport={"width": 1440, "height": 1000}, device_scale_factor=1)
    console_errors: list[str] = []
    page_errors: list[str] = []
    failed_requests: list[dict] = []
    bad_responses: list[dict] = []
    page.on("console", lambda msg: console_errors.append(msg.text) if msg.type == "error" else None)
    page.on("pageerror", lambda err: page_errors.append(str(err)))
    page.on("requestfailed", lambda req: failed_requests.append({"url": req.url, "failure": req.failure}))
    page.on("response", lambda res: bad_responses.append({"url": res.url, "status": res.status}) if res.status >= 400 else None)
    response = page.goto(URL, wait_until="networkidle", timeout=45000)
    results["http_status"] = response.status if response else None
    results["desktop_1440"] = page.evaluate("""() => ({
      viewport: innerWidth, documentWidth: document.documentElement.scrollWidth,
      bodyWidth: document.body.scrollWidth, title: document.title,
      artifacts: document.querySelectorAll('.artifact').length,
      images: [...document.images].map(x => ({src:x.getAttribute('src'), loaded:x.complete && x.naturalWidth>0, width:x.naturalWidth}))
    })""")
    page.screenshot(path=str(OUT / "archive-gallery-terra-desktop-1440.png"), full_page=True)
    page.set_viewport_size({"width": 390, "height": 844})
    results["mobile_390"] = page.evaluate("""() => ({
      viewport: innerWidth, documentWidth: document.documentElement.scrollWidth,
      bodyWidth: document.body.scrollWidth, mainWidth: document.querySelector('main').getBoundingClientRect().width,
      artifacts: document.querySelectorAll('.artifact').length
    })""")
    page.screenshot(path=str(OUT / "archive-gallery-terra-mobile-390.png"), full_page=True)
    page.emulate_media(media="print")
    page.pdf(path=str(PDF), format="A4", print_background=True, prefer_css_page_size=True)
    results["console_errors"] = console_errors
    results["page_errors"] = page_errors
    results["failed_requests"] = failed_requests
    results["bad_responses"] = bad_responses
    browser.close()

doc = fitz.open(PDF)
page_bounds = []
for i, pdf_page in enumerate(doc):
    rect = pdf_page.rect
    blocks = [b for b in pdf_page.get_text("blocks") if len(b) >= 5 and str(b[4]).strip()]
    outside = []
    for b in blocks:
        if b[0] < 34 or b[1] < 34 or b[2] > rect.width - 34 or b[3] > rect.height - 34:
            outside.append([round(b[0], 1), round(b[1], 1), round(b[2], 1), round(b[3], 1)])
    page_bounds.append({"page": i + 1, "blocks": len(blocks), "empty": not bool(blocks), "outside_34pt_safe_area": outside})
    pdf_page.get_pixmap(matrix=fitz.Matrix(0.8, 0.8), alpha=False).save(OUT / f"archive-gallery-terra-print-page-{i + 1}.png")
results["pdf_pages"] = len(doc)
results["pdf_bytes"] = PDF.stat().st_size
results["print_page_bounds"] = page_bounds
RESULT.write_text(json.dumps(results, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(json.dumps({
    "html_sha256": results["html_sha256"],
    "http_status": results["http_status"],
    "desktop_1440": results["desktop_1440"],
    "mobile_390": results["mobile_390"],
    "local_targets": len(results["local_targets"]),
    "target_failures": [x for x in results["local_targets"] if not x.get("exists") or x.get("fragment_exists") is False],
    "print_pages": results["pdf_pages"],
    "empty_print_pages": [x["page"] for x in page_bounds if x["empty"]],
    "out_of_bounds_text_blocks": sum(len(x["outside_34pt_safe_area"]) for x in page_bounds),
    "console_errors": console_errors,
    "page_errors": page_errors,
    "failed_requests": failed_requests,
    "bad_responses": bad_responses,
}, ensure_ascii=False, indent=2))
