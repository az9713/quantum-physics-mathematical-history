"""Independent C59 browser and print checks; outputs are Luna-owned artifacts."""
from pathlib import Path
from playwright.sync_api import sync_playwright

chapter = Path('book/chapters/ch59.html').resolve().as_uri()
with sync_playwright() as pw:
    browser = pw.chromium.launch(headless=True)
    for width in (1440, 390):
        page = browser.new_page(viewport={'width': width, 'height': 900}, device_scale_factor=1)
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.goto(chapter, wait_until='load')
        page.evaluate('MathJax.startup.promise')
        state = page.evaluate('''() => ({
            width: document.documentElement.scrollWidth,
            viewport: innerWidth,
            mathErrors: document.querySelectorAll('mjx-merror,[data-mml-node="merror"]').length,
            rawMath: [...document.querySelectorAll('main')].filter(x => /\\\\\\(|\\\\\\[/.test(x.innerText)).length,
            failedImages: [...document.images].filter(i => !i.complete || !i.naturalWidth).length,
            missingFragments: [...document.querySelectorAll('a[href^="#"]')]
                .filter(a => !document.getElementById(a.hash.slice(1))).map(a => a.hash)
        })''')
        page.screenshot(path=f'book/research/ch59-luna-screen-{width}.png', full_page=True)
        print(width, state, 'pageErrors=', errors)
        if state['width'] != width or state['mathErrors'] or state['failedImages'] or state['missingFragments'] or errors:
            raise SystemExit(f'browser check failed at {width}px')
        if width == 1440:
            page.pdf(path='book/research/ch59-luna-print.pdf', print_background=True, format='A4')
        page.close()
    browser.close()
