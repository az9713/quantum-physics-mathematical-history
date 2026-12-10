import json
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(r"workspace")
OUT = ROOT / "book" / "research"
URL = "[local-preview]/book/lives/englert.html"
console_errors, page_errors, failed, bad = [], [], [], []

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=r"C:\Program Files\Google\Chrome\Application\chrome.exe", headless=True, args=["--no-sandbox"])
    page = browser.new_page(viewport={"width": 1440, "height": 1000}, device_scale_factor=1)
    page.on("console", lambda m: console_errors.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: page_errors.append(str(e)))
    page.on("requestfailed", lambda r: failed.append({"url": r.url, "failure": r.failure}))
    page.on("response", lambda r: bad.append({"url": r.url, "status": r.status}) if r.status >= 400 else None)
    response = page.goto(URL, wait_until="networkidle")
    page.locator(".portrait img").wait_for(state="visible")
    page.wait_for_function("document.querySelector('.portrait img').complete")
    desktop = page.evaluate("""() => ({title:document.title, viewport:[innerWidth,innerHeight], documentWidth:document.documentElement.scrollWidth, documentHeight:document.documentElement.scrollHeight, bodyWidth:document.body.scrollWidth, image:{complete:document.querySelector('.portrait img').complete,naturalWidth:document.querySelector('.portrait img').naturalWidth,naturalHeight:document.querySelector('.portrait img').naturalHeight}, claimCount:document.querySelectorAll('p[id^=LE]').length, brokenFragments:[...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.getElementById(decodeURIComponent(a.hash.slice(1)))).map(a=>a.hash), localLinks:[...document.querySelectorAll('a[href]')].filter(a=>!/^([a-z]+:|#)/i.test(a.getAttribute('href'))).map(a=>a.getAttribute('href'))})""")
    page.screenshot(path=str(OUT / "life-englert-desktop-1440.png"), full_page=False)
    page.set_viewport_size({"width":390,"height":844})
    mobile = page.evaluate("""() => ({viewport:[innerWidth,innerHeight],documentWidth:document.documentElement.scrollWidth,documentHeight:document.documentElement.scrollHeight,bodyWidth:document.body.scrollWidth,mainWidth:document.querySelector('main').getBoundingClientRect().width,imageWidth:document.querySelector('.portrait img').getBoundingClientRect().width})""")
    page.screenshot(path=str(OUT / "life-englert-mobile-390.png"), full_page=False)
    page.locator('a[href="#sources"]').first.click()
    source_nav = page.evaluate("()=>location.hash==='#sources'")
    page.emulate_media(media="print")
    print_style = page.evaluate("""() => ({active:matchMedia('print').matches,htmlBackground:getComputedStyle(document.documentElement).backgroundColor,bodyBackground:getComputedStyle(document.body).backgroundColor,documentWidth:document.documentElement.scrollWidth})""")
    pdf = OUT / "life-englert-print-letter.pdf"
    page.pdf(path=str(pdf), format="Letter", print_background=True)
    result = {"url":URL,"http_status":response.status if response else None,"desktop_1440":desktop,"mobile_390":mobile,"source_navigation_works":source_nav,"print_mode":print_style,"pdf_bytes":pdf.stat().st_size,"console_errors":console_errors,"page_errors":page_errors,"failed_requests":failed,"bad_responses":bad,"screenshots":["life-englert-desktop-1440.png","life-englert-mobile-390.png"],"pdf":"life-englert-print-letter.pdf"}
    (OUT / "life-englert-browser-check.json").write_text(json.dumps(result,indent=2),encoding="utf-8")
    print(json.dumps(result,indent=2))
    browser.close()

