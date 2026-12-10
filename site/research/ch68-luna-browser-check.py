from pathlib import Path
from hashlib import sha256
import json, sys
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[2]
chapter = root / 'book' / 'chapters' / 'ch68.html'
expected = sys.argv[1] if len(sys.argv) > 1 else ''
actual = sha256(chapter.read_bytes()).hexdigest().upper()
if expected and actual != expected.upper():
    raise SystemExit(f'HASH MISMATCH expected={expected} actual={actual}')
errors=[]; result={'sha256':actual,'viewports':[]}
with sync_playwright() as p:
    browser=p.chromium.launch(headless=True)
    for width,height,label in [(1440,1000,'desktop'),(390,844,'mobile')]:
        page=browser.new_page(viewport={'width':width,'height':height},device_scale_factor=1)
        page.on('pageerror',lambda e: errors.append(str(e)))
        page.on('console',lambda msg: errors.append('console:'+msg.text) if msg.type=='error' else None)
        page.goto(chapter.as_uri(),wait_until='load')
        page.evaluate('MathJax.startup.promise')
        page.wait_for_timeout(150)
        data=page.evaluate('''() => ({
          innerWidth, docWidth:document.documentElement.scrollWidth,
          bodyWidth:document.body.scrollWidth,
          mathErrors:document.querySelectorAll('[data-mml-node="merror"], mjx-merror, .MathJax_Error').length,
          renderedMath:document.querySelectorAll('mjx-container').length,
          missingImages:[...document.images].filter(x=>!x.complete||x.naturalWidth===0).map(x=>x.src),
          missingFragments:[...document.querySelectorAll('a[href^="#"]')].map(a=>a.getAttribute('href')).filter(h=>h.length>1&&!document.getElementById(decodeURIComponent(h.slice(1)))),
          equationScrolls:[...document.querySelectorAll('mjx-container[display="true"]')].filter(e=>e.scrollWidth>e.clientWidth+1).length
        })''')
        page.screenshot(path=str(root/'book'/'research'/f'ch68-luna-{label}.png'),full_page=True)
        result['viewports'].append({'label':label,**data})
        page.close()
    page=browser.new_page()
    page.goto(chapter.as_uri(),wait_until='load'); page.evaluate('MathJax.startup.promise')
    pdf=page.pdf(path=str(root/'book'/'research'/'ch68-luna-print.pdf'),format='A4',print_background=True,prefer_css_page_size=True)
    page.close(); browser.close()
result['pageErrors']=errors
print(json.dumps(result,indent=2))
