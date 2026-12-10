from pathlib import Path
from playwright.sync_api import sync_playwright
import hashlib,fitz
b=Path.cwd()/'book';h=b/'chapters/ch67-s01.html';sha='099ef23a818e119e4ef15a758b8ac511700bcc553b9259f03a04990e50456f25';assert hashlib.sha256(h.read_bytes()).hexdigest()==sha
with sync_playwright() as p:
 browser=p.chromium.launch()
 for w in (1440,390):
  page=browser.new_page(viewport={'width':w,'height':900});err=[];page.on('pageerror',lambda e:err.append(str(e)));page.goto(h.as_uri());page.wait_for_function('window.MathJax && MathJax.startup && MathJax.startup.promise');page.evaluate('MathJax.startup.promise')
  d=page.evaluate('''()=>({width:document.documentElement.scrollWidth,math:document.querySelectorAll('mjx-container').length,errors:document.querySelectorAll('mjx-merror,[data-mjx-error]').length,bad:[...document.images].filter(i=>!i.naturalWidth).length,anchors:[...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.getElementById(a.hash.slice(1))).map(a=>a.hash)})''');print(w,d,err,flush=True);assert d['width']==w and not d['errors'] and not d['bad'] and not d['anchors'] and not err
  if w==1440:
   page.evaluate("document.querySelectorAll('details').forEach((e,i)=>e.open=i%2===0)");before=page.locator('details').evaluate_all('(es)=>es.map(e=>e.open)');page.pdf(path=str(b/'reviews/ch67-s01-terra-corrected-print.pdf'),prefer_css_page_size=True,print_background=True);assert page.locator('details').evaluate_all('(es)=>es.map(e=>e.open)')==before
  page.close()
 browser.close()
assert hashlib.sha256(h.read_bytes()).hexdigest()==sha
pdf=fitz.open(b/'reviews/ch67-s01-terra-corrected-print.pdf');print('pages',len(pdf),'words',[len(p.get_text('words')) for p in pdf],flush=True);s=' '.join(p.get_text() for p in pdf)
for i in (1,2,3,4):assert f'Problem {i}' in s
assert all(p.get_text().strip() for p in pdf)

