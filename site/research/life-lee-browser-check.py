import json
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(r"workspace")
OUT = ROOT / "book" / "research"
URL = "[local-preview]/book/lives/lee.html"
errors, failed, bad_responses = [], [], []
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=r"C:\Program Files\Google\Chrome\Application\chrome.exe", headless=True, args=["--no-sandbox"])
    page = browser.new_page(viewport={"width":1440,"height":1000}, device_scale_factor=1)
    page.on("console", lambda msg: errors.append(msg.text) if msg.type=="error" else None)
    page.on("pageerror", lambda err: errors.append(str(err)))
    page.on("requestfailed", lambda req: failed.append({"url":req.url,"failure":req.failure}))
    page.on("response", lambda resp: bad_responses.append({"url":resp.url,"status":resp.status}) if resp.status>=400 else None)
    response=page.goto(URL,wait_until="networkidle")
    desktop=page.evaluate("""() => ({title:document.title,viewport:[innerWidth,innerHeight],document:[document.documentElement.scrollWidth,document.documentElement.scrollHeight],bodyWidth:document.body.scrollWidth,mainWidth:document.querySelector('main').getBoundingClientRect().width,claims:document.querySelectorAll('p[id^=LL]').length,images:document.images.length,brokenFragments:[...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.getElementById(decodeURIComponent(a.hash.slice(1)))).map(a=>a.hash),anchors:[...document.querySelectorAll('a')].length})""")
    page.screenshot(path=str(OUT/"life-lee-desktop-1440.png"),full_page=False)
    page.set_viewport_size({"width":390,"height":844})
    mobile=page.evaluate("""() => ({viewport:[innerWidth,innerHeight],documentWidth:document.documentElement.scrollWidth,documentHeight:document.documentElement.scrollHeight,bodyWidth:document.body.scrollWidth,mainWidth:document.querySelector('main').getBoundingClientRect().width,table:{tableWidth:document.querySelector('table').getBoundingClientRect().width,wrapperWidth:document.querySelector('.table-scroll').clientWidth,scrollWidth:document.querySelector('.table-scroll').scrollWidth,tabIndex:document.querySelector('.table-scroll').tabIndex}})""")
    page.screenshot(path=str(OUT/"life-lee-mobile-390.png"),full_page=False)
    table=page.locator('.table-scroll'); table.focus(); table.evaluate("el=>el.scrollLeft=0"); page.keyboard.press("ArrowRight")
    for _ in range(20): page.keyboard.press("ArrowRight")
    keyboard={"scroll_left_after_arrow_right":table.evaluate("el=>el.scrollLeft"),"scroll_range":table.evaluate("el=>el.scrollWidth-el.clientWidth")}
    page.locator('a[href="#relationships"]').first.click()
    page.wait_for_timeout(750)
    rel=page.locator('.table-scroll')
    rel.scroll_into_view_if_needed()
    page.wait_for_timeout(250)
    relationship_nav=page.evaluate("()=>location.hash==='#relationships'")
    rel.evaluate("el=>el.scrollLeft=0")
    page.wait_for_timeout(300)
    page.screenshot(path=str(OUT/"life-lee-mobile-relationships-left.png"),full_page=False)
    rel.evaluate("el=>el.scrollLeft=el.scrollWidth-el.clientWidth")
    page.wait_for_timeout(500)
    page.screenshot(path=str(OUT/"life-lee-mobile-relationships-right.png"),full_page=False)
    page.emulate_media(media="print")
    print_mode=page.evaluate("""() => ({active:matchMedia('print').matches,htmlBackground:getComputedStyle(document.documentElement).backgroundColor,bodyBackground:getComputedStyle(document.body).backgroundColor,colorScheme:getComputedStyle(document.documentElement).colorScheme,documentWidth:document.documentElement.scrollWidth,claims:document.querySelectorAll('p[id^=LL]').length})""")
    pdf=OUT/"life-lee-print-letter.pdf"; page.pdf(path=str(pdf),format="Letter",print_background=True)
    page.emulate_media(media="screen")
    page.locator('a[href="#sources"]').first.click()
    nav=page.evaluate("()=>location.hash==='#sources'")
    result={"url":URL,"http_status":response.status if response else None,"desktop_1440":desktop,"mobile_390":mobile,"keyboard_table":keyboard,"relationship_anchor_navigation_works":relationship_nav,"relationship_table_scroll_views":["life-lee-mobile-relationships-left.png","life-lee-mobile-relationships-right.png"],"print_mode":print_mode,"pdf_bytes":pdf.stat().st_size,"source_navigation_works":nav,"console_errors":errors,"failed_requests":failed,"bad_responses":bad_responses,"screenshots":["life-lee-desktop-1440.png","life-lee-mobile-390.png"],"pdf":"life-lee-print-letter.pdf"}
    (OUT/"life-lee-browser-check.json").write_text(json.dumps(result,indent=2),encoding="utf-8")
    print(json.dumps(result,indent=2))
    browser.close()
