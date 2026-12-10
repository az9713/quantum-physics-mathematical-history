from pathlib import Path
from urllib.parse import urlsplit,unquote
from playwright.sync_api import sync_playwright
p=Path('book/lives/carl_anderson.html').resolve()
with sync_playwright() as w:
 b=w.chromium.launch(headless=True)
 for width in (1440,390):
  page=b.new_page(viewport={'width':width,'height':900});errs=[];page.on('pageerror',lambda e:errs.append(str(e)))
  page.goto(p.as_uri(),wait_until='load');page.screenshot(path=f'book/research/life-anderson-terra-{width}.png',full_page=True)
  v=page.evaluate('''() => ({width:document.documentElement.scrollWidth, viewport:innerWidth, badImages:[...document.images].filter(x=>!x.complete||!x.naturalWidth).length, missingAnchors:[...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.getElementById(a.hash.slice(1))).map(a=>a.hash), table:(()=>{let e=document.querySelector('.table-scroll');return e?{client:e.clientWidth,scroll:e.scrollWidth}:null})()})''')
  print(width,v,'errors',errs)
  if width==1440: page.pdf(path='book/research/life-anderson-terra-print.pdf',format='Letter',print_background=True)
  page.close()
 b.close()
