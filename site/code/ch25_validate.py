"""Author static, browser, print and SVG checks; not independent review."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import hashlib
import json
import re

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'chapters/ch25.html'


class Parser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.links = [], []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            self.ids.append(attrs['id'])
        for key in ['href', 'src']:
            if key in attrs:
                self.links.append(attrs[key])


source = TARGET.read_text(encoding='utf-8-sig')
parser = Parser()
parser.feed(source)
assert len(parser.ids) == len(set(parser.ids))
clean = re.sub(r'<script\b[^>]*>.*?</script>', '', source, flags=re.S)
assert clean.count(r'\(') == clean.count(r'\)')
assert clean.count(r'\[') == clean.count(r'\]')
segments = re.findall(r'\\\((.*?)\\\)|\\\[(.*?)\\\]', clean, re.S)
for inline, display in segments:
    tex = inline or display
    assert tex.count('{') == tex.count('}'), tex
    assert '<' not in tex and '>' not in tex, tex
    assert not any(ord(c) < 32 and c not in '\n\r' for c in tex), tex
tags = re.findall(r'\\tag\{25\.(\d+)\}', clean)
assert list(map(int, tags)) == list(range(1, 46)), tags
checked = 0
for link in parser.links:
    split = urlsplit(link)
    if split.scheme or split.netloc:
        continue
    dest = (TARGET.parent / unquote(split.path)).resolve() if split.path else TARGET
    assert dest.exists(), link
    if split.fragment and dest.suffix == '.html':
        other = Parser()
        other.feed(dest.read_text(encoding='utf-8-sig'))
        assert unquote(split.fragment) in other.ids, link
    checked += 1

report = {'author_only': True, 'manuscript_sha256': hashlib.sha256(TARGET.read_bytes()).hexdigest(),
          'math_segments': len(segments), 'equation_tags': len(tags), 'local_links': checked,
          'unique_ids': len(parser.ids), 'viewports': [], 'svg_geometry': []}
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe',
                                headless=True)
    report['browser_version'] = browser.version
    page = browser.new_page(viewport={'width': 1440, 'height': 1000})
    errors = []
    page.on('pageerror', lambda err: errors.append(str(err)))
    page.goto(TARGET.as_uri(), wait_until='load')
    page.evaluate('() => MathJax.startup.promise.then(() => undefined)')
    for width in [1440, 390]:
        page.set_viewport_size({'width': width, 'height': 1000})
        report['viewports'].append(page.evaluate('''() => ({
            width: innerWidth, math: document.querySelectorAll('mjx-container').length,
            mathErrors: document.querySelectorAll('mjx-merror').length,
            pageOverflow: document.documentElement.scrollWidth > innerWidth + 1,
            imagesLoaded: [...document.images].every(i => i.complete && i.naturalWidth),
            figurePrefix: getComputedStyle(document.querySelector('figcaption'),'::before').content
        })'''))
        page.evaluate('scrollTo(0,0)')
        page.screenshot(path=str(ROOT / f'research/ch25-opening-{width}.png'))
        for i, fig in enumerate(page.locator('figure').all(), 1):
            fig.screenshot(path=str(ROOT / f'research/ch25-figure-{i}-{width}.png'))
    page.set_viewport_size({'width': 1440, 'height': 1000})
    # A deliberately mixed state tests restoration, rather than an all-open default.
    page.locator('details.solution').first.evaluate('(el) => el.open = true')
    before = page.locator('details.solution').evaluate_all('(els) => els.map(el => el.open)')
    page.evaluate('''() => addEventListener('beforeprint', () => {
        window.ch25AtPrint = [...document.querySelectorAll('details.solution')].map(el => el.open);
    })''')
    page.pdf(path=str(ROOT / 'research/ch25-print-check.pdf'), format='A4', print_background=False)
    at_print = page.evaluate('window.ch25AtPrint')
    after = page.locator('details.solution').evaluate_all('(els) => els.map(el => el.open)')
    assert len(at_print) == 6 and all(at_print)
    assert before == after
    report['print_states'] = {'before': before, 'at_print': at_print, 'after': after}
    page.emulate_media(media='print')
    report['print_display'] = page.locator('details.solution > p').first.evaluate(
        '(el) => getComputedStyle(el).display')
    assert report['print_display'] != 'none'
    page.emulate_media(media='screen')
    report['page_errors'] = errors
    for filename in ['ch25-diatomic.svg', 'ch25-capacity.svg', 'ch25-trap.svg']:
        page.goto((ROOT / 'figures' / filename).as_uri())
        result = page.evaluate('''() => {
            const s=document.documentElement, v=s.viewBox.baseVal, b=s.getBBox();
            return {viewBox:[v.x,v.y,v.width,v.height], content:[b.x,b.y,b.width,b.height],
                clipped:b.x<v.x-1 || b.y<v.y-1 || b.x+b.width>v.x+v.width+1 ||
                        b.y+b.height>v.y+v.height+1};
        }''')
        result['file'] = filename
        report['svg_geometry'].append(result)
        page.screenshot(path=str(ROOT / f'research/{filename[:-4]}-final.png'))
    browser.close()
(ROOT / 'research/ch25-validation.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
print(json.dumps(report, indent=2))
assert not errors
assert all(v['math'] > 400 and not v['mathErrors'] and not v['pageOverflow']
           and v['imagesLoaded'] for v in report['viewports'])
assert not any(v['clipped'] for v in report['svg_geometry'])
