from pathlib import Path
from playwright.sync_api import sync_playwright
from urllib.parse import urlsplit, unquote
from html.parser import HTMLParser
import hashlib
p=Path('book/chapters/ch54-s02.html').resolve();print('hash',hashlib.sha256(p.read_bytes()).hexdigest())
with sync_playwright() as w:
 b=w.chromium.launch(headless=True)
 for width in (1440,390):
  page=b.new_page(viewport={'width':width,'height':900});errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  page.goto(p.as_uri(),wait_until='load');page.wait_for_timeout(3000)
  print(width,page.evaluate('''()=>({scroll:document.documentElement.scrollWidth,viewport:innerWidth,math:document.querySelectorAll('mjx-container').length,mathErrors:document.querySelectorAll('mjx-merror').length,badImages:[...document.images].filter(i=>!i.complete||!i.naturalWidth).length,missing:[...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.getElementById(a.hash.slice(1))).map(a=>a.hash)})'''),'errors',errors)
  page.screenshot(path=f'book/research/ch54-s02-helium3-terra-{width}.png',full_page=True)
  if width==1440:page.pdf(path='book/research/ch54-s02-helium3-terra-print.pdf',format='A4',print_background=True)
  page.close()
 b.close()
