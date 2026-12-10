import json
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT=Path(r"workspace")
OUT=ROOT/"book"/"research"
URL="[local-preview]/book/lives/mills.html"
errors=[]; failed=[]; bad=[]
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=r"C:\Program Files\Google\Chrome\Application\chrome.exe",headless=True,args=["--no-sandbox"])
    page=browser.new_page(viewport={"width":1440,"height":1000},device_scale_factor=1)
    page.on("console",lambda msg: errors.append(msg.text) if msg.type=="error" else None)
    page.on("pageerror",lambda err: errors.append(str(err)))
    page.on("requestfailed",lambda req: failed.append({"url":req.url,"failure":req.failure}))
    page.on("response",lambda resp: bad.append({"url":resp.url,"status":resp.status}) if resp.status>=400 else None)
    response=page.goto(URL,wait_until="networkidle")
    desktop=page.evaluate("""()=>({title:document.title,viewport:[innerWidth,innerHeight],documentWidth:document.documentElement.scrollWidth,bodyWidth:document.body.scrollWidth,mainWidth:document.querySelector('main').getBoundingClientRect().width,claims:document.querySelectorAll('p[id^=LM]').length,images:document.images.length,brokenFragments:[...document.querySelectorAll('a[href^=\"#\"]')].filter(a=>!document.getElementById(decodeURIComponent(a.hash.slice(1)))).map(a=>a.hash)})""")
    page.screenshot(path=str(OUT/"life-mills-desktop-1440.png"),full_page=False)
    page.set_viewport_size({"width":390,"height":844})
    mobile=page.evaluate("""()=>({viewport:[innerWidth,innerHeight],documentWidth:document.documentElement.scrollWidth,bodyWidth:document.body.scrollWidth,mainWidth:document.querySelector('main').getBoundingClientRect().width,table:{wrapper:document.querySelector('.table-scroll').clientWidth,content:document.querySelector('.table-scroll').scrollWidth,tabIndex:document.querySelector('.table-scroll').tabIndex}})""")
    page.screenshot(path=str(OUT/"life-mills-mobile-390.png"),full_page=False)
    table=page.locator('.table-scroll'); table.focus(); table.evaluate("el=>el.scrollLeft=0")
    for _ in range(30): page.keyboard.press("ArrowRight")
    keyboard={"scroll_left_after_arrow_right":table.evaluate("el=>el.scrollLeft"),"available_range":table.evaluate("el=>el.scrollWidth-el.clientWidth")}
    page.locator('a[href="#relationships"]').first.click(); page.wait_for_timeout(250)
    relation_anchor=page.evaluate("()=>location.hash==='#relationships'")
    page.emulate_media(media="print")
    print_style=page.evaluate("""()=>({matches:matchMedia('print').matches,htmlBackground:getComputedStyle(document.documentElement).backgroundColor,bodyBackground:getComputedStyle(document.body).backgroundColor,colorScheme:getComputedStyle(document.documentElement).colorScheme,docWidth:document.documentElement.scrollWidth})""")
    pdf=OUT/"life-mills-print-letter.pdf"; page.pdf(path=str(pdf),format="Letter",print_background=True)
    page.emulate_media(media="screen"); page.locator('a[href="#sources"]').first.click(); source_anchor=page.evaluate("()=>location.hash==='#sources'")
    browser.close()
result={"url":URL,"http_status":response.status if response else None,"desktop_1440":desktop,"mobile_390":mobile,"keyboard_table":keyboard,"relationship_anchor_works":relation_anchor,"print_style":print_style,"pdf_bytes":pdf.stat().st_size,"source_anchor_works":source_anchor,"console_errors":errors,"failed_requests":failed,"bad_responses":bad,"screenshots":["life-mills-desktop-1440.png","life-mills-mobile-390.png"],"pdf":"life-mills-print-letter.pdf"}
(OUT/"life-mills-browser-check.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
print(json.dumps(result,indent=2))
