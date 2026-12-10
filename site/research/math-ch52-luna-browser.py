from pathlib import Path
from playwright.sync_api import sync_playwright
import json, re
from urllib.parse import urlparse, unquote
from pypdf import PdfReader
root=Path(r'workspace')
html=root/'book'/'chapters'/'ch52.html'
out=root/'book'/'research'
errors=[]
with sync_playwright() as p:
    browser=p.chromium.launch(headless=True)
    for width,name in [(1440,'desktop'),(390,'mobile')]:
        page=browser.new_page(viewport={'width':width,'height':1000},device_scale_factor=1)
        page.on('pageerror',lambda e: errors.append(str(e)))
        page.on('console',lambda m: errors.append('console '+m.text) if m.type=='error' else None)
        page.goto(html.as_uri(),wait_until='load')
        page.wait_for_function('window.MathJax && MathJax.startup && MathJax.startup.promise')
        page.evaluate('MathJax.startup.promise')
        page.wait_for_timeout(300)
        metrics=page.evaluate('''() => ({viewport:innerWidth, doc:document.documentElement.scrollWidth, body:document.body.scrollWidth, math:document.querySelectorAll('mjx-container').length, merror:document.querySelectorAll('mjx-container merror').length, images:[...document.images].map(x=>({src:x.currentSrc,complete:x.complete,naturalWidth:x.naturalWidth,rect:x.getBoundingClientRect().toJSON()})), anchors:[...document.querySelectorAll('a[href]')].map(a=>a.getAttribute('href')), rawMath:(document.body.innerText.match(/\\\\\\(|\\\\\\)|\\\\\\[|\\\\\\]/g)||[]).length})''')
        metrics['errors']=errors[:]
        page.screenshot(path=str(out/f'math-ch52-luna-{name}.png'),full_page=True)
        (out/f'math-ch52-luna-{name}.json').write_text(json.dumps(metrics,indent=2),encoding='utf-8')
        page.close()
    page=browser.new_page(viewport={'width':1100,'height':1000})
    page.goto(html.as_uri(),wait_until='load')
    page.evaluate('MathJax.startup.promise')
    page.emulate_media(media='print')
    page.pdf(path=str(out/'math-ch52-luna-print.pdf'),format='A4',print_background=True)
    browser.close()
pdf=PdfReader(str(out/'math-ch52-luna-print.pdf'))
text='\n'.join((p.extract_text() or '') for p in pdf.pages)
(out/'math-ch52-luna-print.txt').write_text(text,encoding='utf-8')
print('errors',errors)
print('pdf pages',len(pdf.pages))
for needle in ['Solution.','The normalized lower eigenvector','strictly less than','The expression applies for']:
 print(repr(needle),needle in text)
