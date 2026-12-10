from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path('book/chapters/ch51.html').resolve().as_uri()
with sync_playwright() as pw:
 b=pw.chromium.launch(headless=True)
 for width in (1440,390):
  page=b.new_page(viewport={'width':width,'height':900},device_scale_factor=1)
  errs=[]; bad=[]
  page.on('pageerror',lambda e:errs.append(str(e)))
  page.on('requestfailed',lambda r:bad.append(r.url))
  page.goto(p,wait_until='load');page.evaluate('MathJax.startup.promise')
  page.screenshot(path=f'book/research/math-ch51-luna-{width}.png',full_page=True)
  metrics=page.evaluate('''() => ({docWidth:document.documentElement.scrollWidth, viewport:innerWidth, math:document.querySelectorAll('mjx-container').length, mathErrors:document.querySelectorAll('mjx-merror').length, raw:((document.body.innerText.match(/\\\\\\(|\\\\\\)|\\\\\\\\\\[/g)||[]).length), images:[...document.images].map(i=>({src:i.getAttribute('src'),ok:i.complete&&i.naturalWidth>0})), anchors:[...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.getElementById(a.hash.slice(1))).map(a=>a.hash)})''')
  print(width,metrics,'pageErrors',errs,'failedRequests',bad)
  if width==1440:
   page.pdf(path='book/research/math-ch51-luna-print.pdf',print_background=True,format='A4')
  page.close()
 b.close()
