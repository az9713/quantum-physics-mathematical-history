"""Static, rendered math, local-link and SVG viewport author verification."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import hashlib
import json
import re
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT / 'chapters/ch15.html'
CHROME = r'C:\Program Files\Google\Chrome\Application\chrome.exe'


class Parser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.links = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            self.ids.append(attrs['id'])
        for key in ['href', 'src']:
            if key in attrs:
                self.links.append(attrs[key])


source = TARGET.read_text(encoding='utf-8')
parser = Parser()
parser.feed(source)
assert len(parser.ids) == len(set(parser.ids))
assert source.count(r'\(') == source.count(r'\)')
assert source.count(r'\[') == source.count(r'\]')
text_source = re.sub(r'<script\b[^>]*>.*?</script>', '', source, flags=re.S)
segments = re.findall(r'\\\((.*?)\\\)|\\\[(.*?)\\\]', text_source, re.S)
for inline, display in segments:
    tex = inline or display
    assert tex.count('{') == tex.count('}'), tex
    assert '<' not in tex and '>' not in tex, tex
    assert not any(ord(c) < 32 and c not in '\n\r' for c in tex)
tags = re.findall(r'\\tag\{15\.(\d+)\}', source)
assert list(map(int, tags)) == list(range(1, 60)), tags
local_links = 0
for link in parser.links:
    split = urlsplit(link)
    if split.scheme or split.netloc:
        continue
    dest = (TARGET.parent / unquote(split.path)).resolve() if split.path else TARGET
    assert dest.exists(), link
    if split.fragment and dest.suffix == '.html':
        other = Parser()
        other.feed(dest.read_text(encoding='utf-8'))
        assert unquote(split.fragment) in other.ids, link
    local_links += 1
report = {'author_only': True, 'independent_review': 'Not performed here',
          'manuscript_sha256': hashlib.sha256(TARGET.read_bytes()).hexdigest(),
          'unique_ids': len(parser.ids), 'numbered_equations': len(tags),
          'math_segments': len(segments), 'local_links': local_links,
          'viewports': [], 'svg_geometry': []}
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=CHROME, headless=True)
    report['browser_version'] = browser.version
    page = browser.new_page(viewport={'width': 1440, 'height': 1000})
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.goto(TARGET.as_uri(), wait_until='load')
    page.evaluate('() => MathJax.startup.promise.then(() => undefined)')
    page.locator('#balmer-tables').evaluate('(e) => e.open = true')
    for width in [1440, 390]:
        page.set_viewport_size({'width': width, 'height': 1000})
        state = page.evaluate('''() => ({width:innerWidth,
          math:document.querySelectorAll('mjx-container').length,
          mathErrors:document.querySelectorAll('mjx-merror').length,
          pageOverflow:document.documentElement.scrollWidth > innerWidth+1,
          imagesLoaded:[...document.images].every(i=>i.complete&&i.naturalWidth),
          figurePrefix:getComputedStyle(document.querySelector('figcaption'),'::before').content,
          scrollableMath:[...document.querySelectorAll('mjx-container[display="true"]')]
             .filter(e=>e.scrollWidth>e.clientWidth+1).length
        })''')
        report['viewports'].append(state)
        page.evaluate('scrollTo(0,0)')
        page.screenshot(path=str(ROOT / f'research/ch15-opening-{width}.png'))
        for name in ['coulomb-selfadjoint', 'ordered-identities', 'vector-reduction',
                     'bounded-degenerate', 'series-total']:
            page.locator('#' + name).scroll_into_view_if_needed()
            page.screenshot(path=str(ROOT / f'research/ch15-{name}-{width}.png'))
        for i, fig in enumerate(page.locator('figure').all(), 1):
            fig.screenshot(path=str(ROOT / f'research/ch15-figure-{i}-{width}.png'))
            if width == 390:
                fig.evaluate('(e)=>e.scrollLeft=e.scrollWidth')
                fig.screenshot(path=str(ROOT / f'research/ch15-figure-{i}-390-right.png'))
                fig.evaluate('(e)=>e.scrollLeft=0')
    page.locator('details').evaluate_all('''ds=>ds.forEach((d,i)=>d.open=i%2===0)''')
    initial_open = page.locator('details').evaluate_all('ds=>ds.map(d=>d.open)')
    page.evaluate("dispatchEvent(new Event('beforeprint'))")
    report['print'] = {'opened_all_details': page.locator('details').evaluate_all(
        'ds=>ds.every(d=>d.open)')}
    page.emulate_media(media='print')
    report['print']['solutions_visible'] = page.locator('.solution').evaluate_all(
        "ds=>ds.every(d=>getComputedStyle(d).display!=='none'&&d.getBoundingClientRect().height>0)")
    page.emulate_media(media='screen')
    page.evaluate("dispatchEvent(new Event('afterprint'))")
    report['print']['restored_original_open_states'] = (
        initial_open == page.locator('details').evaluate_all('ds=>ds.map(d=>d.open)'))
    assert all(report['print'].values())
    for name in ['ch15-radial.svg', 'ch15-stark.svg']:
        page.goto((ROOT / 'figures' / name).as_uri())
        state = page.evaluate('''() => {
          const s=document.documentElement,v=s.viewBox.baseVal,b=s.getBBox();
          return {viewBox:[v.x,v.y,v.width,v.height],
            content:[b.x,b.y,b.width,b.height],
            clipped:b.x<v.x-1||b.y<v.y-1||b.x+b.width>v.x+v.width+1||b.y+b.height>v.y+v.height+1};
        }''')
        state['file'] = name
        report['svg_geometry'].append(state)
    report['page_errors'] = errors
    browser.close()
assert not errors
assert all(v['math'] > 700 and not v['mathErrors'] and not v['pageOverflow']
           and v['imagesLoaded'] for v in report['viewports'])
assert not any(v['clipped'] for v in report['svg_geometry'])
(ROOT / 'research/ch15-validation.json').write_text(
    json.dumps(report, indent=2), encoding='utf-8')
masters = []
for file in ['sources/primary/ch13_schrodinger1926_i.pdf',
             'sources/primary/ch13_schrodinger1926_ii.pdf',
             'sources/primary/ch13_schrodinger1926_iii.pdf',
             'sources/primary/ch12_born_heisenberg_jordan1926_de.pdf',
             'research/ch15-pauli1926-de.pdf',
             'research/ch15-pauli1926-translation.pdf']:
    data = (ROOT / file).read_bytes()
    masters.append({'file': file, 'bytes': len(data),
                    'sha256': hashlib.sha256(data).hexdigest()})
(ROOT / 'research/ch15-source-masters.json').write_text(
    json.dumps(masters, indent=2), encoding='utf-8')
print(json.dumps(report, indent=2))
