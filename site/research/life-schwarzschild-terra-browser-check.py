import json
from pathlib import Path
from playwright.sync_api import sync_playwright
import fitz

ROOT = Path(r"workspace")
OUT = ROOT / "book/research"
HTML = ROOT / "book/lives/schwarzschild.html"
URL = "[local-preview]/book/lives/schwarzschild.html"
results = {}

with sync_playwright() as p:
    browser = p.chromium.launch(
        executable_path=r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        headless=True,
        args=["--no-sandbox"],
    )
    page = browser.new_page(viewport={"width": 1440, "height": 1000}, device_scale_factor=1)
    console, page_errors, failed, bad = [], [], [], []
    page.on("console", lambda m: console.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: page_errors.append(str(e)))
    page.on("requestfailed", lambda r: failed.append({"url": r.url, "failure": r.failure}))
    page.on("response", lambda r: bad.append({"url": r.url, "status": r.status}) if r.status >= 400 else None)
    response = page.goto(URL, wait_until="networkidle", timeout=45000)
    results["http_status"] = response.status if response else None
    results["desktop_1440"] = page.evaluate("""() => ({
      title: document.title,
      viewport: [innerWidth, innerHeight],
      documentWidth: document.documentElement.scrollWidth,
      bodyWidth: document.body.scrollWidth,
      mainWidth: document.querySelector('main').getBoundingClientRect().width,
      claimCount: document.querySelectorAll('p[id^="KS"]').length,
      brokenFragments: [...document.querySelectorAll('a[href^="#"]')]
        .filter(a => !document.getElementById(decodeURIComponent(a.hash.slice(1)))).map(a => a.hash),
      images: [...document.images].map(i => ({src:i.currentSrc,complete:i.complete,naturalWidth:i.naturalWidth,alt:i.alt}))
    })""")
    local_hrefs = page.evaluate("""() => [...new Set([...document.querySelectorAll('a[href]')]
      .map(a => a.getAttribute('href'))
      .filter(h => h && !h.startsWith('http') && !h.startsWith('#') && !h.startsWith('mailto:')))]""")
    results["local_links"] = [
        {"href": href, "exists": (HTML.parent / href.split('#', 1)[0]).resolve().exists()}
        for href in local_hrefs
    ]
    results["claim_links"] = page.evaluate("""() => [...document.querySelectorAll('a[href^="#KS"]')]
      .map(a => ({href:a.getAttribute('href'),exists:!!document.getElementById(a.hash.slice(1))}))""")
    page.screenshot(path=str(OUT / "life-schwarzschild-terra-desktop-1440.png"), full_page=False)
    page.set_viewport_size({"width": 390, "height": 844})
    results["mobile_390"] = page.evaluate("""() => ({
      viewport:[innerWidth,innerHeight],
      documentWidth:document.documentElement.scrollWidth,
      bodyWidth:document.body.scrollWidth,
      mainWidth:document.querySelector('main').getBoundingClientRect().width,
      tableScrollClientWidth:document.querySelector('.table-scroll').clientWidth,
      tableScrollWidth:document.querySelector('.table-scroll').scrollWidth,
      focusableRegion:document.querySelector('.table-scroll').tabIndex,
      regionLabel:document.querySelector('.table-scroll').getAttribute('aria-label')
    })""")
    page.screenshot(path=str(OUT / "life-schwarzschild-terra-mobile-390.png"), full_page=False)
    page.locator('a[href="#sources"]').first.click()
    results["source_navigation_works"] = page.evaluate("()=>location.hash==='#sources'")
    page.emulate_media(media="print")
    results["print_mode"] = page.evaluate("""() => ({
      active:matchMedia('print').matches,
      htmlBackground:getComputedStyle(document.documentElement).backgroundColor,
      bodyBackground:getComputedStyle(document.body).backgroundColor,
      documentWidth:document.documentElement.scrollWidth
    })""")
    pdf = OUT / "life-schwarzschild-terra-print-letter.pdf"
    page.pdf(path=str(pdf), format="Letter", print_background=True)
    doc = fitz.open(pdf)
    bounds = []
    samples = sorted(set([0, 1, len(doc)//2, len(doc)-2, len(doc)-1]))
    for i, pdfpage in enumerate(doc):
        rect = pdfpage.rect
        blocks = [b for b in pdfpage.get_text("blocks") if len(b) >= 5 and str(b[4]).strip()]
        entries = [(round(b[0],1), round(b[1],1), round(b[2],1), round(b[3],1)) for b in blocks]
        bounds.append({
            "page": i+1,
            "width_pt": round(rect.width,1),
            "height_pt": round(rect.height,1),
            "text_blocks": len(blocks),
            "min_x_pt": min((b[0] for b in entries),default=None),
            "max_x_pt": max((b[2] for b in entries),default=None),
            "min_y_pt": min((b[1] for b in entries),default=None),
            "max_y_pt": max((b[3] for b in entries),default=None),
            "outside_18pt_safe_area": [b for b in entries if b[0]<18 or b[1]<18 or b[2]>rect.width-18 or b[3]>rect.height-18],
        })
        if i in samples:
            pdfpage.get_pixmap(matrix=fitz.Matrix(1.25,1.25), alpha=False).save(OUT/f"life-schwarzschild-terra-print-page-{i+1}.png")
    results["pdf_pages"] = len(doc)
    results["pdf_bytes"] = pdf.stat().st_size
    results["print_page_bounds"] = bounds
    results["sample_pages"] = [i+1 for i in samples]
    results["console_errors"] = console
    results["page_errors"] = page_errors
    results["failed_requests"] = failed
    results["bad_responses"] = bad
    browser.close()

(OUT / "life-schwarzschild-terra-browser-check.json").write_text(json.dumps(results, indent=2)+"\n", encoding="utf-8")
print(json.dumps(results, indent=2))
