from pathlib import Path
from playwright.sync_api import sync_playwright
p = Path('book/chapters/ch68.html').resolve().as_uri()
with sync_playwright() as pw:
    browser=pw.chromium.launch(headless=True)
    for width in (1440,390):
        page=browser.new_page(viewport={'width':width,'height':900}, device_scale_factor=1)
        errors=[]
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.goto(p,wait_until='load')
        page.evaluate('MathJax.startup.promise')
        page.screenshot(path=f'book/research/ch68-screen-{width}.png',full_page=True)
        print(width, page.evaluate('''() => JSON.stringify({width:document.documentElement.scrollWidth, viewport:innerWidth, mathErrors:document.querySelectorAll('mjx-merror,[data-mml-node="merror"]').length, failedImages:[...document.images].filter(i=>!i.complete||!i.naturalWidth).length, links:[...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.getElementById(a.hash.slice(1))).map(a=>a.hash)})'''), 'errors', errors)
        if width==1440:
            page.pdf(path='book/research/ch68-print.pdf',print_background=True,format='A4')
        page.close()
    browser.close()






