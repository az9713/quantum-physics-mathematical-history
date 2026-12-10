"""Render C20 at the required widths; record author presentation checks."""
from pathlib import Path
from urllib.parse import unquote, urlparse
import hashlib
import json
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright

BOOK = Path(__file__).resolve().parents[1]
CH = BOOK / 'chapters' / 'ch20.html'
RESEARCH = BOOK / 'research'
soup = BeautifulSoup(CH.read_text(encoding='utf8'), 'html.parser')
broken = []
for tag in soup.select('[href],[src]'):
    ref = tag.get('href', tag.get('src', ''))
    u = urlparse(ref)
    if u.scheme or not u.path:
        if not u.path and u.fragment and not soup.find(id=u.fragment):
            broken.append(ref)
        continue
    target = (CH.parent / unquote(u.path)).resolve()
    if not target.exists():
        broken.append(ref)
    elif u.fragment and target.suffix == '.html':
        other = BeautifulSoup(target.read_text(encoding='utf8'), 'html.parser')
        if not other.find(id=u.fragment):
            broken.append(ref)
duplicates = sorted({t['id'] for t in soup.select('[id]')
                     if len(soup.select(f'[id="{t["id"]}"]')) > 1})
out = {'sha256': hashlib.sha256(CH.read_bytes()).hexdigest(),
       'broken_local_links': broken, 'duplicate_ids': duplicates, 'viewports': []}
with sync_playwright() as p:
    edge = Path('C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe')
    options = {'headless': True, 'args': ['--allow-file-access-from-files']}
    if edge.exists():
        options['executable_path'] = str(edge)
    browser = p.chromium.launch(**options)
    for width in [1440, 390]:
        page = browser.new_page(viewport={'width': width, 'height': 1000})
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.goto(CH.as_uri(), wait_until='load')
        page.wait_for_function('window.MathJax && MathJax.startup && MathJax.startup.promise')
        page.evaluate('async () => {await MathJax.startup.promise;}')
        state = page.evaluate('''() => ({
          width: innerWidth, documentWidth: document.documentElement.scrollWidth,
          math: document.querySelectorAll('mjx-container').length,
          mathErrors: [...document.querySelectorAll('mjx-merror,[data-mjx-error]')].map(x=>x.textContent),
          redMath: [...document.querySelectorAll('mjx-container [fill="red"],mjx-container [stroke="red"]')].map(x=>x.textContent),
          failedImages: [...document.images].filter(x=>!x.complete||!x.naturalWidth).map(x=>x.src)
        })''')
        page.screenshot(path=str(RESEARCH / f'ch20-opening-{width}.png'))
        # Every source block containing the custom macro is located from its TeX input.
        indices = page.evaluate("""()=>MathJax.startup.document.getMathItemsWithin(document.body).map((m,i)=>({i,tex:m.math})).filter(x=>x.tex.includes('\\\\slashed')).map(x=>x.i)""")
        state['slashFormulaCount'] = len(indices)
        for n, index in enumerate(indices, 1):
            loc = page.locator('mjx-container').nth(index)
            loc.screenshot(path=str(RESEARCH / f'ch20-slash-{n}-{width}.png'))
        for n, anchor in enumerate(['figure-dispersion', 'figure-zeeman'], 1):
            loc = page.locator('#' + anchor)
            loc.screenshot(path=str(RESEARCH / f'ch20-figure-{n}-{width}.png'))
            if width == 390:
                loc.evaluate('(el)=>{el.scrollLeft=el.scrollWidth;}')
                loc.screenshot(path=str(RESEARCH / f'ch20-figure-{n}-{width}-right.png'))
                loc.evaluate('(el)=>{el.scrollLeft=0;}')
        page.locator('#sonine').scroll_into_view_if_needed()
        page.screenshot(path=str(RESEARCH / f'ch20-sonine-{width}.png'))
        before = page.locator('.problem details').evaluate_all('(els)=>els.map(x=>x.open)')
        page.evaluate("window.dispatchEvent(new Event('beforeprint'))")
        during = page.locator('.problem details').evaluate_all('(els)=>els.map(x=>x.open)')
        page.evaluate("window.dispatchEvent(new Event('afterprint'))")
        after = page.locator('.problem details').evaluate_all('(els)=>els.map(x=>x.open)')
        state.update({'pageErrors': errors, 'solution_count': len(before),
                      'print_all_open': all(during), 'states_restored': before == after})
        if width == 1440:
            page.emulate_media(media='print')
            state['printRedMath'] = page.locator('mjx-container [fill="red"],mjx-container [stroke="red"]').count()
            for n, index in enumerate(indices, 1):
                page.locator('mjx-container').nth(index).screenshot(path=str(RESEARCH / f'ch20-slash-{n}-print.png'))
            page.pdf(path=str(RESEARCH/'ch20-print-check.pdf'), format='A4',
                     print_background=True, prefer_css_page_size=True)
        out['viewports'].append(state)
        page.close()
    browser.close()
(RESEARCH/'ch20-validation.json').write_text(json.dumps(out, indent=2), encoding='utf8')
print(json.dumps(out, indent=2))
assert not broken and not duplicates
for x in out['viewports']:
    assert x['documentWidth'] <= x['width'] + 1
    assert not x['mathErrors'] and not x['redMath'] and not x['failedImages'] and not x['pageErrors']
    assert x['slashFormulaCount'] == 4
    assert not x.get('printRedMath', 0)
    assert x['print_all_open'] and x['states_restored']
