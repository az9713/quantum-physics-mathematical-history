from pathlib import Path
from playwright.sync_api import sync_playwright
import hashlib,fitz
b=Path.cwd()/'book'; h=b/'chapters/ch57-s01.html'; expected='d3f3dc2d53ecc47a7dd011b6ad67215b57ef3a15e6892e42fe2fcd29fc5c1d3b'; assert hashlib.sha256(h.read_bytes()).hexdigest()==expected
with sync_playwright() as p:
 browser=p.chromium.launch()
 for w in (1440,390):
  page=browser.new_page(viewport={'width':w,'height':900});errs=[];page.on('pageerror',lambda e:errs.append(str(e)));page.goto(h.as_uri());page.wait_for_function('window.MathJax && MathJax.startup && MathJax.startup.promise');page.evaluate('MathJax.startup.promise')
  d=page.evaluate('''() => ({width:document.documentElement.scrollWidth,math:document.querySelectorAll('mjx-container').length,error:document.querySelectorAll('mjx-merror,[data-mjx-error]').length,bad:[...document.images].filter(e=>!e.naturalWidth).length})''');print(w,d,errs,flush=True);assert d['width']==w and not d['error'] and not d['bad'] and not errs
  if w==1440:
   page.evaluate("document.querySelectorAll('details').forEach((e,i)=>e.open=i%2===0)"); before=page.locator('details').evaluate_all('(es)=>es.map(e=>e.open)');page.pdf(path=str(b/'reviews/ch57-s01-terra-successor-print.pdf'),prefer_css_page_size=True,print_background=True);assert page.locator('details').evaluate_all('(es)=>es.map(e=>e.open)')==before
  page.close()
 browser.close()
assert hashlib.sha256(h.read_bytes()).hexdigest()==expected
pdf=fitz.open(b/'reviews/ch57-s01-terra-successor-print.pdf');print('pages',len(pdf),'words',[len(p.get_text('words')) for p in pdf],flush=True)
full=' '.join(p.get_text() for p in pdf)
for i in range(1,8): assert f'Problem {i}' in full
assert all(p.get_text().strip() for p in pdf)

