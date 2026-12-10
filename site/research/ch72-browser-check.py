from pathlib import Path
import hashlib, json, re, subprocess
from playwright.sync_api import sync_playwright

ROOT=Path(__file__).resolve().parents[2]
CH=ROOT/"book"/"chapters"/"ch72.html"
IMG=ROOT/"book"/"research"/"ch72-point-charge.svg"
PDF=ROOT/"book"/"research"/"ch72-print-check.pdf"
OUT=ROOT/"book"/"research"
with sync_playwright() as p:
    browser=p.chromium.launch(headless=True)
    page=browser.new_page(viewport={"width":1440,"height":1000},device_scale_factor=1)
    errors=[]; failed=[]
    page.on("pageerror",lambda e:errors.append(str(e)))
    page.on("requestfailed",lambda r:failed.append({"url":r.url,"failure":r.failure}))
    page.goto(CH.as_uri(),wait_until="load")
    page.wait_for_function("window.MathJax && MathJax.startup && MathJax.startup.promise")
    page.evaluate("MathJax.startup.promise")
    page.wait_for_function("[...document.images].every(i=>i.complete&&i.naturalWidth>0)")
    page.wait_for_timeout(250)
    page.screenshot(path=str(OUT/"ch72-browser-1440.png"),full_page=True)
    desktop=page.evaluate("""() => ({
      viewport:innerWidth,documentWidth:document.documentElement.scrollWidth,
      formulas:document.querySelectorAll('mjx-container').length,
      errors:document.querySelectorAll('mjx-merror').length,
      image:document.querySelector('figure img').currentSrc,
      imageWidth:document.querySelector('figure img').getBoundingClientRect().width,
      brokenAnchors:[...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.getElementById(a.hash.slice(1))).map(a=>a.hash),
      brokenImages:[...document.images].filter(i=>!i.complete||!i.naturalWidth).map(i=>i.src),
      details:[...document.querySelectorAll('details')].map(d=>d.open)
    })""")
    page.set_viewport_size({"width":390,"height":844})
    page.wait_for_timeout(250)
    page.screenshot(path=str(OUT/"ch72-browser-390.png"),full_page=True)
    mobile=page.evaluate("""() => ({
      viewport:innerWidth,documentWidth:document.documentElement.scrollWidth,
      formulas:document.querySelectorAll('mjx-container').length,
      errors:document.querySelectorAll('mjx-merror').length,
      image:document.querySelector('figure img').currentSrc,
      imageWidth:document.querySelector('figure img').getBoundingClientRect().width,
      imageFits:document.querySelector('figure img').getBoundingClientRect().width<=innerWidth
    })""")
    states=page.evaluate("""() => {
      const ds=[...document.querySelectorAll('details')];
      ds.forEach((d,i)=>d.open=i%2===0);
      const initial=ds.map(d=>d.open);
      window.dispatchEvent(new Event('beforeprint'));
      return {initial,allOpen:ds.every(d=>d.open)};
    }""")
    page.emulate_media(media="print")
    print_layout=page.evaluate("""() => ({
      mainMargin:getComputedStyle(document.querySelector('main')).margin,
      mainMarginBottom:getComputedStyle(document.querySelector('main')).marginBottom,
      pageRule:[...document.styleSheets].map(s=>{try{return [...s.cssRules].map(r=>r.cssText)}catch(e){return []}}).flat().filter(x=>x.startsWith('@page')),
      bodyHeight:document.body.getBoundingClientRect().height,
      mainHeight:document.querySelector('main').getBoundingClientRect().height,
      lastChild:document.querySelector('main').lastElementChild?.tagName,
      lastChildBottom:document.querySelector('main').lastElementChild?.getBoundingClientRect().bottom
    })""")
    page.evaluate("window.dispatchEvent(new Event('afterprint'))")
    restored=page.evaluate("[...document.querySelectorAll('details')].map(d=>d.open)")
    # Generate the PDF in a fresh page. Dispatching a synthetic beforeprint on
    # the page being printed can make Chromium paginate the synthetic event
    # lifecycle itself and add a blank trailing sheet.
    print_page=browser.new_page(viewport={"width":1440,"height":1000})
    print_page.goto(CH.as_uri(),wait_until="load")
    print_page.wait_for_function("window.MathJax && MathJax.startup && MathJax.startup.promise")
    print_page.evaluate("MathJax.startup.promise")
    print_page.evaluate("[...document.querySelectorAll('details')].forEach((d,i)=>d.open=i%2===0)")
    pdf_initial=print_page.evaluate("[...document.querySelectorAll('details')].map(d=>d.open)")
    print_page.emulate_media(media="print")
    print_page.pdf(path=str(PDF),format="A4",print_background=True)
    pdf_restored=print_page.evaluate("[...document.querySelectorAll('details')].map(d=>d.open)")
    print_page.close()
    browser.close()

pdf_pages=None; pdf_nonempty_pages=None; solution_terms={}
try:
    import fitz
    doc=fitz.open(PDF); pdf_pages=len(doc)
    page_text=[pg.get_text() for pg in doc]
    pdf_nonempty_pages=[i+1 for i,t in enumerate(page_text) if t.strip()]
    full=re.sub(r"\s+"," ","\n".join(page_text))
    for term in ("Problem 1","Problem 2","Problem 3","Problem 4","Problem 5","Problem 6",
                 "The calculation integrates","A finite quantum theory would require",
                 "distributional divergence acts","The zero mode is longitudinal/gauge"):
        solution_terms[term]=term in full
except Exception as e:
    solution_terms={"pdf_text_check_error":repr(e)}
result={"chapter_sha256":hashlib.sha256(CH.read_bytes()).hexdigest(),
        "figure_sha256":hashlib.sha256(IMG.read_bytes()).hexdigest(),
        "desktop":desktop,"mobile":mobile,"page_errors":errors,"failed_requests":failed,
        "beforeprint":states,"restored_details":restored,
        "pdf_initial_details":pdf_initial,"pdf_restored_details":pdf_restored,"pdf_pages":pdf_pages,
        "pdf_nonempty_pages":pdf_nonempty_pages,"pdf_solution_terms":solution_terms,
        "print_layout":print_layout}
(OUT/"ch72-browser-check.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
print(json.dumps(result,indent=2))

