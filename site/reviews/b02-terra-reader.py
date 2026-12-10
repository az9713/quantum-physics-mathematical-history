from pathlib import Path
from playwright.sync_api import sync_playwright
import hashlib,fitz
b=Path.cwd()/'book';h=b/'bridges/b02.html';sha='db8f2cdd05d92671e901438cf78f6f503b0b981b46042832ef7c5be684c3c585';assert hashlib.sha256(h.read_bytes()).hexdigest()==sha
with sync_playwright() as p:
 browser=p.chromium.launch()
 for w in (1440,390):
  page=browser.new_page(viewport={'width':w,'height':900});err=[];page.on('pageerror',lambda e:err.append(str(e)));page.goto(h.as_uri());page.wait_for_function('window.MathJax && MathJax.startup && MathJax.startup.promise');page.evaluate('MathJax.startup.promise')
  d=page.evaluate('''()=>({width:document.documentElement.scrollWidth,math:document.querySelectorAll('mjx-container').length,errors:document.querySelectorAll('mjx-merror,[data-mjx-error]').length,bad:[...document.images].filter(i=>!i.naturalWidth).length})''');print(w,d,err,flush=True);assert d['width']==w and not d['errors'] and not d['bad'] and not err
  if w==1440:
   page.evaluate("document.querySelectorAll('details')[1].open=true");before=page.locator('details').evaluate_all('(es)=>es.map(e=>e.open)');page.pdf(path=str(b/'reviews/b02-terra-print.pdf'),prefer_css_page_size=True,print_background=True);after=page.locator('details').evaluate_all('(es)=>es.map(e=>e.open)');print('states',before,after,flush=True);assert before==after
  page.close()
 browser.close()
assert hashlib.sha256(h.read_bytes()).hexdigest()==sha
pdf=fitz.open(b/'reviews/b02-terra-print.pdf'); print('page words',[len(p.get_text('words')) for p in pdf],flush=True);s=' '.join(p.get_text() for p in pdf);assert all(f'Problem {i}.' in s for i in (1,2,3))
