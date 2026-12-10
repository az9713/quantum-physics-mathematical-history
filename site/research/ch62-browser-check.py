from pathlib import Path
import json
import hashlib
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
CHAPTER = ROOT / "book" / "chapters" / "ch62.html"
PDF = ROOT / "book" / "research" / "ch62-print-check.pdf"
RESULT = ROOT / "book" / "research" / "ch62-browser-check-result.json"
DESKTOP_SHOT = ROOT / "book" / "research" / "ch62-browser-1440.png"
MOBILE_SHOT = ROOT / "book" / "research" / "ch62-browser-390.png"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1440, "height": 1000}, device_scale_factor=1)
    errors = []
    failed_requests = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.on("requestfailed", lambda request: failed_requests.append({"url":request.url,"failure":request.failure}))
    page.goto(CHAPTER.as_uri(), wait_until="load")
    page.wait_for_function("window.MathJax && MathJax.startup && MathJax.startup.promise")
    page.evaluate("MathJax.startup.promise")
    page.locator("figure img").scroll_into_view_if_needed()
    page.wait_for_function("[...document.images].every(i => i.complete && i.naturalWidth > 0)")
    page.wait_for_timeout(250)
    page.screenshot(path=str(DESKTOP_SHOT))
    desktop = page.evaluate("""() => ({
      width: innerWidth, scrollWidth: document.documentElement.scrollWidth,
      formulaCount: document.querySelectorAll('mjx-container').length,
      mathErrors: document.querySelectorAll('mjx-container .mjx-merror, mjx-merror').length,
      imageComplete: [...document.images].every(i => i.complete && i.naturalWidth > 0),
      selectedFigure: document.querySelector('figure img')?.currentSrc,
      brokenLocalLinks: [...document.querySelectorAll('a[href^="#"]')].filter(a => !document.getElementById(a.hash.slice(1))).map(a => a.hash),
      details: [...document.querySelectorAll('details')].map(d => d.open),
      rawMath: ['(', '[', ')', ']'].some(c => document.body.innerText.includes(String.fromCharCode(92)+c))
    })""")
    page.set_viewport_size({"width": 390, "height": 844})
    page.wait_for_timeout(100)
    page.locator("figure img").scroll_into_view_if_needed()
    page.screenshot(path=str(MOBILE_SHOT))
    mobile = page.evaluate("""() => ({width: innerWidth, scrollWidth: document.documentElement.scrollWidth,
      formulaCount: document.querySelectorAll('mjx-container').length,
      mathErrors: document.querySelectorAll('mjx-container .mjx-merror, mjx-merror').length,
      imageComplete: [...document.images].every(i => i.complete && i.naturalWidth > 0),
      selectedFigure: document.querySelector('figure img')?.currentSrc,
      overwideMath:[...document.querySelectorAll('mjx-container[display="true"]')]
        .filter(e=>e.scrollWidth>e.clientWidth+2 || e.getBoundingClientRect().width>innerWidth+2)
        .map(e=>({width:e.getBoundingClientRect().width,scrollWidth:e.scrollWidth,clientWidth:e.clientWidth,
          overflow:getComputedStyle(e).overflowX,text:e.textContent.slice(0,80)}))})""")
    before = page.evaluate("""() => {
      const ds=[...document.querySelectorAll('details')];
      ds.forEach((d,i)=>d.open=i%2===0);
      window.dispatchEvent(new Event('beforeprint'));
      return {allOpen:ds.every(d=>d.open), saved:window.__ch62PrintOpened,
        initial:[true,false,true,false,true,false]};
    }""")
    page.emulate_media(media="print")
    print_figure = page.evaluate("document.querySelector('figure img')?.currentSrc")
    page.pdf(path=str(PDF), format="A4", print_background=True)
    page.evaluate("window.dispatchEvent(new Event('afterprint'))")
    restored = page.evaluate("""() => ({restored:window.__ch62PrintRestored,
      states:[...document.querySelectorAll('details')].map(d=>d.open)})""")
    browser.close()

result={"chapter_sha256":hashlib.sha256(CHAPTER.read_bytes()).hexdigest(),
        "svg_sha256":hashlib.sha256((ROOT/'book/research/ch62-asymptotic-freedom.svg').read_bytes()).hexdigest(),
        "desktop":desktop,"mobile":mobile,"page_errors":errors,"failed_requests":failed_requests,
        "beforeprint":before,"print_restore":restored,"print_figure":print_figure,"pdf":str(PDF),
        "screenshots":[str(DESKTOP_SHOT),str(MOBILE_SHOT)]}
RESULT.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,indent=2))
