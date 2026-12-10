import asyncio, json, pathlib
from playwright.async_api import async_playwright

BOOK = pathlib.Path(__file__).resolve().parents[1]
HTML = BOOK / 'lives' / 'yang.html'
OUT = BOOK / 'research'
URL = HTML.as_uri()

async def main():
    result = {'url': URL, 'checks': []}
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page(viewport={'width': 1440, 'height': 900}, device_scale_factor=1)
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        await page.goto(URL, wait_until='networkidle')
        await page.screenshot(path=str(OUT / 'life-yang-1440.png'), full_page=True)
        result['title'] = await page.title()
        for width, height, label in [(1440,900,'desktop'),(390,844,'mobile')]:
            await page.set_viewport_size({'width':width,'height':height})
            dims = await page.evaluate('''() => ({innerWidth, docWidth:document.documentElement.scrollWidth, bodyWidth:document.body.scrollWidth, height:document.documentElement.scrollHeight, title:document.title, missingAnchors:[...document.querySelectorAll('a[href^="#"]')].map(a=>a.getAttribute('href').slice(1)).filter(id=>!document.getElementById(id))})''')
            result['checks'].append({'mode':label,**dims})
            if label == 'mobile': await page.screenshot(path=str(OUT / 'life-yang-390.png'), full_page=True)
        links = await page.evaluate('''() => [...document.querySelectorAll('a[href]')].map(a=>a.getAttribute('href')).filter(h=>!h.startsWith('http') && !h.startsWith('#') && !h.startsWith('mailto:'))''')
        result['local_links'] = []
        for href in links:
            target = (HTML.parent / href.split('#',1)[0]).resolve()
            result['local_links'].append({'href':href,'exists':target.exists(),'target':str(target)})
        await page.emulate_media(media='print')
        await page.pdf(path=str(OUT / 'life-yang-print.pdf'), format='A4', print_background=True)
        result['page_errors'] = errors
        await browser.close()
    (OUT / 'life-yang-browser-check.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result,indent=2))

asyncio.run(main())

