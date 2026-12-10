from pathlib import Path
from urllib.parse import urlsplit,unquote
from playwright.sync_api import sync_playwright
p=Path('book/lives/philip_anderson.html').resolve()
with sync_playwright() as w:
 b=w.chromium.launch(headless=True)
 for width in (1440,390):
  page=b.new_page(viewport={'width':width,'height':900}); errs=[];page.on('pageerror',lambda e:errs.append(str(e)))
  page.goto(p.as_uri(),wait_until='load');page.screenshot(path=f'book/research/life-philip-anderson-{width}.png',full_page=True)
  v=page.evaluate('''() => ({width:document.documentElement.scrollWidth,viewport:innerWidth,badImages:[...document.images].filter(x=>!x.complete||!x.naturalWidth).length,missing:[...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.getElementById(a.hash.slice(1))).map(a=>a.hash)})''')
  print(width,v,'errors',errs)
  if width==1440: page.pdf(path='book/research/life-philip-anderson-print.pdf',format='Letter',print_background=True)
  page.close()
 b.close()
from html.parser import HTMLParser
class P(HTMLParser):
 def __init__(self): super().__init__();self.links=[]
 def handle_starttag(self,t,a):
  if t=='a': self.links.extend(v for k,v in a if k=='href')
x=P();x.feed(p.read_text(encoding='utf-8')); bad=[]
for h in x.links:
 u=urlsplit(h)
 if not u.scheme and u.path and not (p.parent/unquote(u.path)).exists():bad.append(h)
print('local targets missing',bad,'links',len(x.links))
