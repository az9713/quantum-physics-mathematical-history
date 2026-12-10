from pathlib import Path
import hashlib, json
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
CHAPTER = ROOT / "book" / "chapters" / "ch67.html"
SVG = ROOT / "book" / "research" / "ch67-vacuum-potential.svg"
PDF = ROOT / "book" / "research" / "ch67-print-check.pdf"
RESULT = ROOT / "book" / "research" / "ch67-browser-check.json"
DESKTOP = ROOT / "book" / "research" / "ch67-browser-1440.png"
MOBILE = ROOT / "book" / "research" / "ch67-browser-390.png"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={"width": 1440, "height": 1000}, device_scale_factor=1)
    errors, failed = [], []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("requestfailed", lambda r: failed.append({"url": r.url, "failure": r.failure}))
    page.goto(CHAPTER.as_uri(), wait_until="load")
    page.wait_for_function("window.MathJax && MathJax.startup && MathJax.startup.promise")
    page.evaluate("MathJax.startup.promise")
    page.locator("figure img").scroll_into_view_if_needed()
    page.wait_for_function("[...document.images].every(i=>i.complete&&i.naturalWidth>0)")
    page.wait_for_timeout(300)
    page.screenshot(path=str(DESKTOP), full_page=True)
    desktop = page.evaluate("""() => ({
      viewport:innerWidth, documentWidth:document.documentElement.scrollWidth,
      formulas:document.querySelectorAll('mjx-container').length,
      mathErrors:document.querySelectorAll('mjx-merror').length,
      brokenAnchors:[...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.getElementById(a.hash.slice(1))).map(a=>a.hash),
      brokenImages:[...document.images].filter(i=>!i.complete||!i.naturalWidth).map(i=>i.src),
      figureCaption:getComputedStyle(document.querySelector('figcaption'),'::before').content,
      initialDetails:[...document.querySelectorAll('details')].map(d=>d.open)
    })""")
    page.set_viewport_size({"width":390,"height":844})
    page.wait_for_timeout(150)
    page.screenshot(path=str(MOBILE), full_page=True)
    mobile = page.evaluate("""() => ({
      viewport:innerWidth, documentWidth:document.documentElement.scrollWidth,
      formulas:document.querySelectorAll('mjx-container').length,
      mathErrors:document.querySelectorAll('mjx-merror').length,
      imageWidth:document.querySelector('figure img').getBoundingClientRect().width,
      figurePanelsVisible:document.querySelector('figure img').getBoundingClientRect().width<=innerWidth
    })""")
    states = page.evaluate("""() => {
      const ds=[...document.querySelectorAll('details')];
      ds.forEach((d,i)=>d.open=i%2===0);
      const initial=ds.map(d=>d.open);
      window.dispatchEvent(new Event('beforeprint'));
      return {initial,allOpen:ds.every(d=>d.open)};
    }""")
    page.emulate_media(media="print")
    page.pdf(path=str(PDF),format="A4",print_background=True)
    page.evaluate("window.dispatchEvent(new Event('afterprint'))")
    restored=page.evaluate("[...document.querySelectorAll('details')].map(d=>d.open)")
    browser.close()

result={"chapter_sha256":hashlib.sha256(CHAPTER.read_bytes()).hexdigest(),
        "svg_sha256":hashlib.sha256(SVG.read_bytes()).hexdigest(),
        "desktop":desktop,"mobile":mobile,"page_errors":errors,"failed_requests":failed,
        "beforeprint":states,"restored_details":restored,
        "pdf":str(PDF),"screenshots":[str(DESKTOP),str(MOBILE)]}
RESULT.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
print(json.dumps(result,indent=2))
