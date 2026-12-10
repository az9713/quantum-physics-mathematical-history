from pathlib import Path
from urllib.parse import urlsplit,unquote
from html.parser import HTMLParser
from playwright.sync_api import sync_playwright
import hashlib,sys
for name in (sys.argv[1:] or ['weinberg','salam']):
 p=Path(f'book/lives/{name}.html').resolve()
 print(name,'sha256',hashlib.sha256(p.read_bytes()).hexdigest())
 with sync_playwright() as w:
  b=w.chromium.launch(headless=True)
  for width in (1440,390):
   page=b.new_page(viewport={'width':width,'height':900}); errors=[]
   page.on('pageerror',lambda e:errors.append(str(e)))
   page.goto(p.as_uri(),wait_until='load')
   page.screenshot(path=f'book/research/life-{name}-terra-{width}.png',full_page=True)
   val=page.evaluate('''()=>({viewport:innerWidth,scroll:document.documentElement.scrollWidth,missing:[...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.getElementById(a.hash.slice(1))).map(a=>a.hash),badImages:[...document.images].filter(x=>!x.complete||!x.naturalWidth).length})''')
   print(width,val,'errors',errors)
   if width==1440:page.pdf(path=f'book/research/life-{name}-terra-print.pdf',format='Letter',print_background=True)
   page.close()
  b.close()
 class Parser(HTMLParser):
  def __init__(self):super().__init__();self.links=[]
  def handle_starttag(self,t,a):self.links += [v for k,v in a if k=='href']
 x=Parser();x.feed(p.read_text(encoding='utf8'));bad=[]
 for h in x.links:
  u=urlsplit(h)
  if not u.scheme and u.path and not (p.parent/unquote(u.path)).exists():bad.append(h)
 print('links',len(x.links),'missing local',bad)

