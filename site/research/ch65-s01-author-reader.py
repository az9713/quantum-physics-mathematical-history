from pathlib import Path
from playwright.sync_api import sync_playwright
import hashlib,fitz
b=Path.cwd()/'book';h=b/'chapters/ch65-s01.html';sha=hashlib.sha256(h.read_bytes()).hexdigest();print('start',sha,flush=True)
with sync_playwright() as p:
 browser=p.chromium.launch()
 for w in (1440,390):
  page=browser.new_page(viewport={'width':w,'height':900});err=[];page.on('pageerror',lambda e:err.append(str(e)));page.goto(h.as_uri());page.wait_for_function('window.MathJax&&MathJax.startup&&MathJax.startup.promise');page.evaluate('MathJax.startup.promise');d=page.evaluate('''()=>({width:document.documentElement.scrollWidth,math:document.querySelectorAll('mjx-container').length,errors:[...document.querySelectorAll('mjx-merror,[data-mjx-error]')].map(x=>x.textContent),bad:[...document.images].filter(i=>!i.naturalWidth).length,anchors:[...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.getElementById(a.hash.slice(1))).map(a=>a.hash)})''');print(w,d,err,flush=True)
  if w==1440:
   page.evaluate("document.querySelectorAll('details')[1].open=true");page.pdf(path=str(b/'research/ch65-s01-author-print.pdf'),prefer_css_page_size=True,print_background=True);print('states',page.locator('details').evaluate_all('(es)=>es.map(e=>e.open)'),flush=True)
  page.close()
 browser.close()
print('end',hashlib.sha256(h.read_bytes()).hexdigest(),flush=True)
pdf=fitz.open(b/'research/ch65-s01-author-print.pdf');print('pages',len(pdf),'words',[len(p.get_text('words')) for p in pdf])
