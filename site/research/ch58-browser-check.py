from pathlib import Path
import json
from playwright.sync_api import sync_playwright
import fitz
from bs4 import BeautifulSoup

PROJECT=Path(__file__).resolve().parents[2]
CHAPTER=PROJECT/'book'/'chapters'/'ch58.html'
OUT=PROJECT/'book'/'research'
PDF=PROJECT/'book'/'reviews'/'ch58-author-check.pdf'
result={"chapter":str(CHAPTER)}
errors=[]
with sync_playwright() as pw:
    browser=pw.chromium.launch(headless=True)
    page=browser.new_page(viewport={"width":1440,"height":1100},device_scale_factor=1)
    page.on("pageerror",lambda e: errors.append(str(e)))
    page.on("console",lambda m: errors.append("console:"+m.text) if m.type=="error" else None)
    page.goto(CHAPTER.as_uri(),wait_until="load")
    page.wait_for_function("window.MathJax && MathJax.startup && MathJax.startup.promise")
    page.wait_for_timeout(400)
    result["desktop"]=page.evaluate("""() => ({viewport:innerWidth,documentWidth:document.documentElement.scrollWidth,bodyWidth:document.body.scrollWidth,math:document.querySelectorAll('mjx-container').length,mathErrors:document.querySelectorAll('mjx-merror').length,imageOK:[...document.images].every(x=>x.complete&&x.naturalWidth>0)})""")
    page.screenshot(path=str(OUT/'ch58-desktop.png'),full_page=True)
    page.set_viewport_size({"width":390,"height":844})
    page.wait_for_timeout(150)
    result["mobile"]=page.evaluate("""() => ({viewport:innerWidth,documentWidth:document.documentElement.scrollWidth,bodyWidth:document.body.scrollWidth,math:document.querySelectorAll('mjx-container').length,mathErrors:document.querySelectorAll('mjx-merror').length,tableRegions:[...document.querySelectorAll('.table-scroll')].map(e=>({width:e.clientWidth,contentWidth:e.scrollWidth,focusable:e.tabIndex>=0})),figureWidth:Math.round(document.querySelector('figure img').getBoundingClientRect().width)})""")
    page.screenshot(path=str(OUT/'ch58-mobile.png'),full_page=True)
    details=page.locator('details')
    states=[i%2==0 for i in range(details.count())]
    for i,state in enumerate(states):
        details.nth(i).evaluate('(el,v)=>{el.open=v}',state)
    page.set_viewport_size({"width":1440,"height":1100})
    page.pdf(path=str(PDF),format="A4",print_background=True)
    during=page.evaluate("({opened:window.__c58PrintOpened===true,restored:window.__c58PrintRestored===true})")
    after=[details.nth(i).evaluate('(el)=>el.open') for i in range(details.count())]
    result["print"]={"pages":0,"bytes":PDF.stat().st_size,"statesBefore":states,"statesDuring":during["opened"],"handlerRestored":during["restored"],"statesAfter":after,"statesRestored":after==states}
    browser.close()
pdf=fitz.open(PDF)
texts=[p.get_text() for p in pdf]
alltext=" ".join(" ".join(t.split()) for t in texts)
headings=["1. Check the single-constituent charge formula","2. Derive the charge and strangeness","3. Prove the trace decomposition","4. Apply the rate formula","5. Find the baryon labels","6. Why the rate coefficient"]
passages=["All three additive labels reverse under charge conjugation.","because the available phase-space/form-factor integral differs.","Starting from","Squaring gives the coefficient","Different thresholds, form factors, spins or interference invalidate the simplification."]
blocks=[b for page in pdf for b in page.get_text("blocks") if len(b)>4 and str(b[4]).strip()]
result["print"].update({"pages":len(texts),"blankPages":[i+1 for i,t in enumerate(texts) if not t.strip()],"solutionHeadings":[h in alltext for h in headings],"solutionPassages":[q in alltext for q in passages],"textBoundsPt":{"left":round(min(b[0] for b in blocks),1),"right":round(max(b[2] for b in blocks),1),"pageWidth":round(pdf[0].rect.width,1)}})
soup=BeautifulSoup(CHAPTER.read_text(encoding="utf-8"),"html.parser")
bad=[]
for a in soup.select("a[href]"):
    href=a["href"]
    if href.startswith(("http:","https:","mailto:","#")): continue
    target=(CHAPTER.parent/href.split("#",1)[0]).resolve()
    if not target.exists(): bad.append(href)
result["localLinkFailures"]=bad
result["pageErrors"]=errors
(OUT/'ch58-browser-validation.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
print(json.dumps(result,indent=2,ensure_ascii=False))




