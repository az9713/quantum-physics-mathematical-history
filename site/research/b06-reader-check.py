"""Actual reader and print checks for the newly authored, permitted B06 resource."""
from pathlib import Path
import hashlib
import json
import re
import sys
import fitz
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright

B = Path(__file__).resolve().parents[1]
relative = sys.argv[1] if len(sys.argv) > 1 else 'bridges/b06.html'
target = (B / relative).resolve()
assert target.is_relative_to(B.resolve()), 'Reader target must stay inside the book.'
assert target.relative_to(B.resolve()).as_posix().lower() not in {
    'chapters/ch43.html', 'chapters/ch44.html', 'chapters/ch46.html',
    'chapters/ch55.html', 'chapters/ch60.html'
}, 'This resource has an explicit preview refusal; do not render it.'
prefix = target.stem
digest = hashlib.sha256(target.read_bytes()).hexdigest()
report = {'html_sha256': digest, 'viewports': []}
soup = BeautifulSoup(target.read_text(encoding='utf-8'), 'html.parser')
problems = sorted(set(re.findall(r'Problem\s+(\d+)\.', soup.get_text(' ', strip=True))))
assert len(soup.select('[id]')) == len({x['id'] for x in soup.select('[id]')})
with sync_playwright() as pw:
    browser = pw.chromium.launch()
    for width in [1440, 390]:
        page = browser.new_page(viewport={'width': width, 'height': 1000})
        errors = []
        page.on('pageerror', lambda error: errors.append(str(error)))
        page.goto(target.as_uri())
        page.wait_for_function('window.MathJax && MathJax.startup && MathJax.startup.promise')
        page.evaluate('MathJax.startup.promise')
        row = page.evaluate('''() => ({
          width: innerWidth, documentWidth: document.documentElement.scrollWidth,
          mathCount: document.querySelectorAll('mjx-container').length,
          mathErrors: document.querySelectorAll('mjx-merror,[data-mjx-error]').length,
          failedImages: [...document.images].filter(x => !x.complete || !x.naturalWidth).map(x=>x.src),
          missingAnchors: [...document.querySelectorAll('a[href^="#"]')].map(x=>x.hash.slice(1)).filter(x=>!document.getElementById(x))
        })''')
        row['pageErrors'] = errors
        page.screenshot(path=str(B / f'research/{prefix}-{width}.png'), full_page=True)
        assert row['width'] == row['documentWidth'], row
        assert not row['mathErrors'] and not row['failedImages'] and not errors and not row['missingAnchors'], row
        if width == 1440:
            row['mixedState'] = page.evaluate('''() => {
              const ds=[...document.querySelectorAll('details')]; ds.forEach((d,i)=>d.open=i%2===0);
              const states=ds.map(d=>d.open); dispatchEvent(new Event('beforeprint'));
              const expanded=ds.every(d=>d.open);dispatchEvent(new Event('afterprint'));
              return {states,expanded,restored:ds.every((d,i)=>d.open===states[i])};
            }''')
            assert row['mixedState']['expanded'] and row['mixedState']['restored']
            pdf = B / f'research/{prefix}-author-print.pdf'
            page.pdf(path=str(pdf), prefer_css_page_size=True, print_background=True)
            after = page.locator('details').evaluate_all('(xs)=>xs.map(d=>d.open)')
            assert after == row['mixedState']['states']
            doc = fitz.open(pdf)
            all_text = '\n'.join(p.get_text() for p in doc)
            assert all(f'Problem {i}.' in all_text for i in problems)
            bounds = []
            for i, sheet in enumerate(doc):
                blocks = [fitz.Rect(block[:4]) for block in sheet.get_text('blocks') if block[6] == 0]
                bad = [list(r) for r in blocks if not sheet.rect.contains(r)]
                bounds.append({'page': i+1, 'text_blocks': len(blocks), 'outside_page': bad})
                sheet.get_pixmap(matrix=fitz.Matrix(1, 1)).save(str(B / f'research/{prefix}-print-p{i+1}.png'))
            row['print'] = {'pages': len(doc), 'bounds': bounds, 'all_solutions_present': True}
            assert all(not x['outside_page'] for x in bounds)
        report['viewports'].append(row)
        page.close()
    browser.close()
assert digest == hashlib.sha256(target.read_bytes()).hexdigest()
(B / f'research/{prefix}-reader-results.json').write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8')
print(json.dumps(report, indent=2))
