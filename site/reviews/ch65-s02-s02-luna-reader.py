from __future__ import annotations
import hashlib,json,sys
from pathlib import Path
import fitz
from playwright.sync_api import sync_playwright

ROOT=Path(__file__).resolve().parents[1]
HTML=ROOT/"chapters/ch65-s02.html"
PREFIX=ROOT/"reviews/ch65-s02-s02-luna"
raw0=hashlib.sha256(HTML.read_bytes()).hexdigest()
assert raw0=="b560ad9e8c7c7edfd64b2bf6662e25c591e2d2e56149c4f4a5042db93e9deb9f"
result={"raw_sha256_start":raw0,"views":[]}
with sync_playwright() as p:
    browser=p.chromium.launch()
    for width in (1440,390):
        page=browser.new_page(viewport={"width":width,"height":900},device_scale_factor=1)
        errors=[]
        page.on("pageerror",lambda e: errors.append(str(e)))
        page.on("requestfailed",lambda r: errors.append(r.url))
        page.goto(HTML.as_uri(),wait_until="load")
        page.evaluate("MathJax.startup.promise")
        view=page.evaluate("""() => {
          const plot=document.querySelector('.plot'); const before=plot.scrollLeft; plot.scrollLeft=9999;
          return {documentWidth:document.documentElement.scrollWidth,viewport:innerWidth,
            math:document.querySelectorAll('mjx-container').length,
            mathErrors:[...document.querySelectorAll('mjx-merror,[data-mml-node=merror]')].map(x=>x.textContent),
            brokenImages:[...document.images].filter(x=>!x.naturalWidth).map(x=>x.src),
            brokenAnchors:[...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.getElementById(a.hash.slice(1))).map(a=>a.hash),
            plot:{client:plot.clientWidth,full:plot.scrollWidth,moved:plot.scrollLeft-before}};
        }""")
        view["pageErrors"]=errors
        result["views"].append(view)
        page.evaluate("document.querySelector('.plot').scrollLeft=0")
        page.screenshot(path=str(PREFIX.with_name(PREFIX.name+f"-{width}.png")),full_page=True)
        if width==1440:
            page.evaluate("document.querySelectorAll('details').forEach((d,i)=>d.open=i%2===1)")
            result["details_before"]=page.locator("details").evaluate_all("es=>es.map(e=>e.open)")
            pdfpath=PREFIX.with_name(PREFIX.name+"-print.pdf")
            page.pdf(path=str(pdfpath),prefer_css_page_size=True,print_background=True)
            result["details_after"]=page.locator("details").evaluate_all("es=>es.map(e=>e.open)")
        page.close()
    browser.close()
pdf=fitz.open(pdfpath)
words=[pg.get_text("words") for pg in pdf]
full=" ".join(" ".join(pg.get_text() for pg in pdf).split())
passages=["Symmetry and","cancellation and translation","Both","canceled by differentiating","exactly the massless result"]
result["print"]={"pages":len(pdf),"words_per_page":[len(w) for w in words],
 "outside_sheet_pages":[i+1 for i,ws in enumerate(words) if any(w[0]<0 or w[1]<0 or w[2]>pdf[i].rect.width or w[3]>pdf[i].rect.height for w in ws)],
 "solution_labels":[f"Problem {i}" in full for i in range(1,6)],
 "solution_passages":[s in full for s in passages],
 "pdf_sha256":hashlib.sha256(pdfpath.read_bytes()).hexdigest()}
result["raw_sha256_end"]=hashlib.sha256(HTML.read_bytes()).hexdigest()
assert result["raw_sha256_end"]==raw0
(PREFIX.with_name(PREFIX.name+"-reader.json")).write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
print(json.dumps(result,indent=2))
