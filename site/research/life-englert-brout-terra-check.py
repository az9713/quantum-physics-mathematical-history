from pathlib import Path
from urllib.parse import urlsplit,unquote
from playwright.sync_api import sync_playwright
from html.parser import HTMLParser
for name in ('englert','brout'):
 p=Path(f'book/lives/{name}.html').resolve()
 with sync_playwright() as w:
  b=w.chromium.launch(headless=True)
  for width in (1440,390):
   page=b.new_page(viewport={'width':width,'height':900}); errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
   page.goto(p.as_uri(),wait_until='load');page.screenshot(path=f'book/research/life-{name}-terra-{width}.png',full_page=True)
   v=page.evaluate('''() => ({width:document.documentElement.scrollWidth,viewport:innerWidth,badImages:[...document.images].filter(x=>!x.complete||!x.naturalWidth).map(x=>x.src),missing:[...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.getElementById(a.hash.slice(1))).map(a=>a.hash)})''')
   print(name,width,v,'errors',errors)
   if width==1440:page.pdf(path=f'book/research/life-{name}-terra-print.pdf',format='Letter',print_background=True)
   page.close()
  b.close()
 class P(HTMLParser):
  def __init__(self):super().__init__();self.links=[]
  def handle_starttag(self,t,a):self.links.extend(v for k,v in a if k=='href')
 x=P();x.feed(p.read_text(encoding='utf-8'));bad=[]
 for h in x.links:
  u=urlsplit(h)
  if not u.scheme and u.path and not (p.parent/unquote(u.path)).exists():bad.append(h)
 print(name,'missing local files',bad,'links',len(x.links))
