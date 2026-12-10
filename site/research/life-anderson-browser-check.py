import json
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(r"workspace")
OUT = ROOT / "book" / "research"
URL = "[local-preview]/book/lives/carl_anderson.html"
errors, failed, bad_responses = [], [], []
with sync_playwright() as p:
    browser = p.chromium.launch(
        executable_path=r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        headless=True,
        args=["--no-sandbox"],
    )
    page = browser.new_page(viewport={"width": 1440, "height": 1000}, device_scale_factor=1)
    page.on("console", lambda msg: errors.append(msg.text) if msg.type == "error" else None)
    page.on("pageerror", lambda err: errors.append(str(err)))
    page.on("requestfailed", lambda req: failed.append({"url": req.url, "failure": req.failure}))
    page.on("response", lambda resp: bad_responses.append({"url": resp.url, "status": resp.status}) if resp.status >= 400 else None)
    response = page.goto(URL, wait_until="networkidle")
    desktop = page.evaluate("""() => ({
      title: document.title, viewport:[innerWidth,innerHeight],
      document:[document.documentElement.scrollWidth,document.documentElement.scrollHeight],
      bodyWidth:document.body.scrollWidth, mainWidth:document.querySelector('main').getBoundingClientRect().width,
      claims:document.querySelectorAll('p[id^=LCA]').length,
      images:document.images.length,
      brokenFragments:[...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.getElementById(decodeURIComponent(a.hash.slice(1)))).map(a=>a.hash)
    })""")
    page.screenshot(path=str(OUT / "life-anderson-desktop-1440.png"), full_page=False)
    page.set_viewport_size({"width": 390, "height": 844})
    mobile = page.evaluate("""() => ({
      viewport:[innerWidth,innerHeight], documentWidth:document.documentElement.scrollWidth,
      documentHeight:document.documentElement.scrollHeight, bodyWidth:document.body.scrollWidth,
      mainWidth:document.querySelector('main').getBoundingClientRect().width,
      table:{tableWidth:document.querySelector('table').getBoundingClientRect().width,
        wrapperWidth:document.querySelector('.table-scroll').clientWidth,
        scrollWidth:document.querySelector('.table-scroll').scrollWidth}
    })""")
    page.screenshot(path=str(OUT / "life-anderson-mobile-390.png"), full_page=False)
    page.emulate_media(media="print")
    print_mode = page.evaluate("""() => ({
      print:matchMedia('print').matches,
      htmlBackground:getComputedStyle(document.documentElement).backgroundColor,
      bodyBackground:getComputedStyle(document.body).backgroundColor,
      bodyColor:getComputedStyle(document.body).color,
      colorScheme:getComputedStyle(document.documentElement).colorScheme,
      documentWidth:document.documentElement.scrollWidth,
      claims:document.querySelectorAll('p[id^=LCA]').length
    })""")
    pdf_path = OUT / "life-anderson-print-letter.pdf"
    page.pdf(path=str(pdf_path), format="Letter", print_background=True)
    page.emulate_media(media="screen")
    page.locator('a[href="#sources"]').first.click()
    source_nav = page.evaluate("() => location.hash === '#sources'")
    result = {
      "url": URL, "http_status": response.status if response else None,
      "desktop_1440": desktop, "mobile_390": mobile, "print": print_mode,
      "pdf_bytes": pdf_path.stat().st_size, "source_navigation_works": source_nav,
      "console_errors": errors, "failed_requests": failed, "bad_responses": bad_responses,
      "screenshots": ["life-anderson-desktop-1440.png", "life-anderson-mobile-390.png"],
      "pdf": "life-anderson-print-letter.pdf"
    }
    print(json.dumps(result, indent=2))
    browser.close()
