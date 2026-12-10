from pathlib import Path
from playwright.sync_api import sync_playwright
import fitz,hashlib
b=Path.cwd()/'book'; h=b/'chapters/ch62-s02.html'; sha='1361f5f650763f910417f51b3e392170d4d2438fbfd5828e6e9072437f071918';assert hashlib.sha256(h.read_bytes()).hexdigest()==sha
with sync_playwright() as p:
 browser=p.chromium.launch()
 for width in (1440,390):
  page=browser.new_page(viewport={'width':width,'height':900});err=[];page.on('pageerror',lambda e:err.append(str(e)))
  page.goto(h.as_uri());page.wait_for_function('window.MathJax && MathJax.startup && MathJax.startup.promise');page.evaluate('MathJax.startup.promise')
  data=page.evaluate('''() => ({width:innerWidth,body:document.documentElement.scrollWidth,math:document.querySelectorAll('mjx-container').length,merror:document.querySelectorAll('mjx-merror,[data-mjx-error]').length,bad:[...document.images].filter(i=>!i.naturalWidth).length})''');print(data,err);assert data['body']==width and data['merror']==data['bad']==0 and not err
  if width==1440: page.pdf(path=str(b/'reviews/ch62-s02-terra-print.pdf'),prefer_css_page_size=True,print_background=True)
  page.close()
 browser.close()
assert hashlib.sha256(h.read_bytes()).hexdigest()==sha
doc=fitz.open(b/'reviews/ch62-s02-terra-print.pdf');print('pages',len(doc));s=' '.join(p.get_text() for p in doc);assert 'Problem 1.' in s and 'Problem 2.' in s
