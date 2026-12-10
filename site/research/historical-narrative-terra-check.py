"""Reader, link, and print checks for the documentary historical narrative."""
from __future__ import annotations

import json
from pathlib import Path

import fitz
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright

ROOT = Path(r"workspace")
HTML = ROOT / "book/historical-narrative.html"
OUT = ROOT / "book/research"
URL = "[local-preview]/book/historical-narrative.html"
RESULT = OUT / "historical-narrative-terra-check.json"
PDF = OUT / "historical-narrative-terra-print-a4.pdf"


def local_target_audit() -> list[dict]:
    soup = BeautifulSoup(HTML.read_text(encoding="utf-8"), "html.parser")
    findings = []
    for link in soup.find_all("a", href=True):
        href = link["href"]
        if href.startswith(("http:", "https:", "mailto:", "#")):
            continue
        relative, _, fragment = href.partition("#")
        path = (HTML.parent / relative).resolve()
        record = {"href": href, "exists": path.exists()}
        if fragment and path.exists():
            target = BeautifulSoup(path.read_text(encoding="utf-8"), "html.parser").find(id=fragment)
            record["fragment_exists"] = target is not None
        findings.append(record)
    return findings


results: dict = {"html_sha256": __import__("hashlib").sha256(HTML.read_bytes()).hexdigest()}
results["local_targets"] = local_target_audit()
with sync_playwright() as playwright:
    browser = playwright.chromium.launch(
        executable_path=r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        headless=True,
        args=["--no-sandbox"],
    )
    page = browser.new_page(viewport={"width": 1440, "height": 1000}, device_scale_factor=1)
    console_errors, page_errors, failed_requests, bad_responses = [], [], [], []
    page.on("console", lambda message: console_errors.append(message.text) if message.type == "error" else None)
    page.on("pageerror", lambda error: page_errors.append(str(error)))
    page.on("requestfailed", lambda request: failed_requests.append({"url": request.url, "failure": request.failure}))
    page.on("response", lambda response: bad_responses.append({"url": response.url, "status": response.status}) if response.status >= 400 else None)
    response = page.goto(URL, wait_until="networkidle", timeout=45000)
    results["http_status"] = response.status if response else None
    page.screenshot(path=str(OUT / "historical-narrative-terra-desktop-1440.png"), full_page=False)
    results["desktop_1440"] = page.evaluate("""() => ({
        title: document.title,
        viewport: innerWidth,
        documentWidth: document.documentElement.scrollWidth,
        bodyWidth: document.body.scrollWidth,
        heading: document.querySelector('h1')?.innerText,
        anchors: [...document.querySelectorAll('p[id^="HN"]')].map(p => p.id),
        links: document.querySelectorAll('a').length
    })""")
    page.set_viewport_size({"width": 390, "height": 844})
    page.screenshot(path=str(OUT / "historical-narrative-terra-mobile-390.png"), full_page=True)
    results["mobile_390"] = page.evaluate("""() => ({
        viewport: innerWidth,
        documentWidth: document.documentElement.scrollWidth,
        bodyWidth: document.body.scrollWidth,
        mainWidth: document.querySelector('main')?.getBoundingClientRect().width,
        firstFocusTarget: (() => { const a=document.querySelector('nav a'); a?.focus(); return document.activeElement?.textContent?.trim(); })()
    })""")
    page.emulate_media(media="print")
    page.pdf(path=str(PDF), format="A4", print_background=True, prefer_css_page_size=True)
    results["print_mode"] = page.evaluate("""() => ({
        active: matchMedia('print').matches,
        background: getComputedStyle(document.body).backgroundColor,
        documentWidth: document.documentElement.scrollWidth
    })""")
    results["console_errors"] = console_errors
    results["page_errors"] = page_errors
    results["failed_requests"] = failed_requests
    results["bad_responses"] = bad_responses
    browser.close()

doc = fitz.open(PDF)
page_bounds = []
for index, pdf_page in enumerate(doc):
    rect = pdf_page.rect
    text_blocks = [block for block in pdf_page.get_text("blocks") if len(block) >= 5 and str(block[4]).strip()]
    boxes = [(block[0], block[1], block[2], block[3]) for block in text_blocks]
    safe = []
    for x0, y0, x1, y1 in boxes:
        if x0 < 34 or y0 < 34 or x1 > rect.width - 34 or y1 > rect.height - 34:
            safe.append([round(x0, 1), round(y0, 1), round(x1, 1), round(y1, 1)])
    page_bounds.append({
        "page": index + 1,
        "width_pt": round(rect.width, 1),
        "height_pt": round(rect.height, 1),
        "text_blocks": len(text_blocks),
        "empty_text_page": not bool(text_blocks),
        "min_x_pt": round(min((box[0] for box in boxes), default=0), 1),
        "max_x_pt": round(max((box[2] for box in boxes), default=0), 1),
        "outside_34pt_safe_area": safe,
    })
    pdf_page.get_pixmap(matrix=fitz.Matrix(0.8, 0.8), alpha=False).save(OUT / f"historical-narrative-terra-print-page-{index + 1}.png")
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
    "local_target_failures": [x for x in results["local_targets"] if not x.get("exists") or x.get("fragment_exists") is False],
    "print_pages": results["pdf_pages"],
    "empty_print_pages": [x["page"] for x in results["print_page_bounds"] if x["empty_text_page"]],
    "out_of_bounds_text_blocks": sum(len(x["outside_34pt_safe_area"]) for x in results["print_page_bounds"]),
    "console_errors": results["console_errors"],
    "page_errors": results["page_errors"],
    "failed_requests": results["failed_requests"],
    "bad_responses": results["bad_responses"],
}, ensure_ascii=False, indent=2))
