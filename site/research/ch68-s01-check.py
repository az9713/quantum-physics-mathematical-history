from pathlib import Path
from urllib.parse import urlsplit,unquote
from playwright.sync_api import sync_playwright
p=Path('book/chapters/ch68-s01.html').resolve()
with sync_playwright() as w:
 b=w.chromium.launch(headless=True)
 for width in (1440,390):
  page=b.new_page(viewport={'width':width,'height':900});errs=[];page.on('pageerror',lambda e:errs.append(str(e)))
  page.goto(p.as_uri(),wait_until='load');page.wait_for_function('window.MathJax && MathJax.startup && MathJax.startup.promise');page.evaluate('MathJax.startup.promise');page.screenshot(path=f'book/research/ch68-s01-{width}.png',full_page=True)
  print(width,page.evaluate('''() => ({width:document.documentElement.scrollWidth,viewport:innerWidth,mathErrors:document.querySelectorAll('mjx-merror').length,math:document.querySelectorAll('mjx-container').length,images:[...document.images].filter(x=>!x.complete||!x.naturalWidth).map(x=>x.src),missing:[...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.getElementById(a.hash.slice(1))).map(a=>a.hash)})'''),'errors',errs)
  if width==1440:page.pdf(path='book/research/ch68-s01-print.pdf',format='A4',print_background=True)
  page.close()
 b.close()
from html.parser import HTMLParser
class P(HTMLParser):
 def __init__(self):super().__init__();self.links=[]
 def handle_starttag(self,t,a):
  self.links += [v for k,v in a if (t,k) in [('a','href'),('img','src'),('link','href'),('script','src')]]
x=P();x.feed(p.read_text(encoding='utf-8'));bad=[]
for h in x.links:
 u=urlsplit(h)
 if not u.scheme and u.path and not (p.parent/unquote(u.path)).exists():bad.append(h)
print('missing local files',bad,'total links/assets',len(x.links))

