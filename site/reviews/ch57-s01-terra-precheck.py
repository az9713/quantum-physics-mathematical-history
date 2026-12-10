from pathlib import Path
from playwright.sync_api import sync_playwright
import hashlib
b=Path.cwd()/'book'; h=b/'chapters/ch57-s01.html'; sha=hashlib.sha256(h.read_bytes()).hexdigest();print('SHA',sha,flush=True)
with sync_playwright() as p:
 browser=p.chromium.launch()
 for w in (1440,390):
  page=browser.new_page(viewport={'width':w,'height':900}); errors=[];page.on('pageerror',lambda e: errors.append(str(e)))
  page.goto(h.as_uri());page.wait_for_function('window.MathJax && MathJax.startup && MathJax.startup.promise');page.evaluate('MathJax.startup.promise')
  print(w,page.evaluate('''() => ({width:document.documentElement.scrollWidth,math:document.querySelectorAll('mjx-container').length,errors:[...document.querySelectorAll('mjx-merror,[data-mjx-error]')].map(e=>e.textContent),imgs:[...document.images].filter(e=>!e.naturalWidth).map(e=>e.src)})'''),errors,flush=True)
  page.close()
 browser.close()
print('end SHA',hashlib.sha256(h.read_bytes()).hexdigest())
