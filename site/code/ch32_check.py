"""C32 actual backslash-TeX, links, desktop/mobile, figures and print checks."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import hashlib
import json
import re
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
TARGET = ROOT/'chapters/ch32.html'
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
no_scripts = re.sub(r'<script\b[^>]*>.*?</script>', '', source, flags=re.S)
segments = re.findall(r'\\\((.*?)\\\)|\\\[(.*?)\\\]', no_scripts, re.S)
for inline, display in segments:
    tex = inline or display
    assert tex.count('{') == tex.count('}'), tex
    assert '<' not in tex and '>' not in tex, tex
    assert not any(ord(c) < 32 and c not in '\n\r' for c in tex)
tags = re.findall(r'\\tag\{32\.(\d+)\}', source)
assert list(map(int, tags)) == list(range(1, 60)), tags
links = 0
for link in parser.links:
    split = urlsplit(link)
    if split.scheme or split.netloc:
        continue
    dest = (TARGET.parent/unquote(split.path)).resolve() if split.path else TARGET
    assert dest.exists(), link
    if split.fragment and dest.suffix == '.html':
        other = Parser()
        other.feed(dest.read_text(encoding='utf-8'))
        assert unquote(split.fragment) in other.ids, link
    links += 1
report = {'author_only': True, 'independent_acceptance': 'Not claimed',
          'manuscript_sha256': hashlib.sha256(TARGET.read_bytes()).hexdigest(),
          'ids': len(parser.ids), 'numbered_equations': len(tags),
          'validated_backslash_math_segments': len(segments), 'local_links': links,
          'viewports': [], 'svg_geometry': []}
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=CHROME, headless=True)
    report['browser_version'] = browser.version
    page = browser.new_page(viewport={'width': 1440, 'height': 1000})
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.goto(TARGET.as_uri(), wait_until='load')
    page.evaluate('()=>MathJax.startup.promise.then(()=>undefined)')
    for width in [1440, 390]:
        page.set_viewport_size({'width': width, 'height': 1000})
        result = page.evaluate('''()=>({width:innerWidth,
          math:document.querySelectorAll('mjx-container').length,
          mathErrors:document.querySelectorAll('mjx-merror').length,
          overflow:document.documentElement.scrollWidth>innerWidth+1,
          loadedImages:[...document.images].every(i=>i.complete&&i.naturalWidth),
          scrollableDisplays:[...document.querySelectorAll('mjx-container[display="true"]')]
            .filter(e=>e.scrollWidth>e.clientWidth+1).length})''')
        assert result['math'] == len(segments)
        assert not result['mathErrors'] and not result['overflow'] and result['loadedImages']
        report['viewports'].append(result)
        page.evaluate('scrollTo(0,0)')
        page.screenshot(path=str(ROOT/f'research/ch32-opening-{width}.png'))
        for name in ['finite-resolvent', 'sw-operator-theorem', 'finite-singlet-theorem',
                     'twisted-sea-theorem', 'fermion-trace-theorem', 'truncation-theorem']:
            page.locator('#'+name).scroll_into_view_if_needed()
            page.screenshot(path=str(ROOT/f'research/ch32-{name}-{width}.png'))
        for i, figure in enumerate(page.locator('figure').all(), 1):
            figure.screenshot(path=str(ROOT/f'research/ch32-figure-{i}-{width}.png'))
            if width == 390:
                figure.locator('.table-scroll').evaluate('(e)=>e.scrollLeft=e.scrollWidth')
                figure.screenshot(path=str(ROOT/f'research/ch32-figure-{i}-390-right.png'))
                figure.locator('.table-scroll').evaluate('(e)=>e.scrollLeft=0')
    page.locator('details').evaluate_all('ds=>ds.forEach((d,i)=>d.open=i%2===0)')
    states = page.locator('details').evaluate_all('ds=>ds.map(d=>d.open)')
    page.evaluate("dispatchEvent(new Event('beforeprint'))")
    report['print'] = {'opened_all_details': page.locator('details').evaluate_all('ds=>ds.every(d=>d.open)')}
    page.set_viewport_size({'width': 794, 'height': 1123})
    page.emulate_media(media='print')
    report['print']['visible_solutions'] = page.locator('.solution').evaluate_all(
        "ds=>ds.every(d=>getComputedStyle(d).display!=='none'&&d.getBoundingClientRect().height>0)")
    report['print']['unclipped_display_svgs'] = page.locator('mjx-container[display="true"] > svg').evaluate_all(
        "ss=>ss.every(s=>s.getBoundingClientRect().width<=s.parentElement.clientWidth+1)")
    page.pdf(path=str(ROOT/'research/ch32-print-check.pdf'), format='A4', print_background=True)
    page.emulate_media(media='screen')
    page.evaluate("dispatchEvent(new Event('afterprint'))")
    report['print']['restored_original_open_states'] = (
        states == page.locator('details').evaluate_all('ds=>ds.map(d=>d.open)'))
    assert all(report['print'].values())
    page.set_viewport_size({'width': 1440, 'height': 1000})
    for name in ['ch32-'+n+'.svg' for n in ['spectral','hf','local','scaling','orthogonality','chain']]:
        page.goto((ROOT/'figures'/name).as_uri())
        state = page.evaluate('''()=>{const s=document.documentElement,v=s.viewBox.baseVal,b=s.getBBox();
          return {viewBox:[v.x,v.y,v.width,v.height],bbox:[b.x,b.y,b.width,b.height],
          clipped:b.x<v.x-1||b.y<v.y-1||b.x+b.width>v.x+v.width+1||b.y+b.height>v.y+v.height+1};}''')
        state['file'] = name
        assert not state['clipped']
        page.screenshot(path=str(ROOT/f'research/ch32-svg-{name}.png'))
        report['svg_geometry'].append(state)
    assert not errors
    report['page_errors'] = errors
    browser.close()
(ROOT/'research/ch32-validation.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
print(json.dumps(report, indent=2))
