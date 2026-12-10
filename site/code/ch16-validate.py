"""Author static/browser/print/SVG checks; not independent math acceptance."""
from pathlib import Path
import re
import hashlib
import json
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
target = root / 'chapters/ch16.html'
source = target.read_text('utf-8')
soup = BeautifulSoup(source, 'html.parser')
ids = [n['id'] for n in soup.select('[id]')]
assert len(ids) == len(set(ids)), 'Duplicate IDs'
for node in soup(['script', 'style']):
    node.decompose()
plain = soup.get_text()
math = re.findall(r'\\\((.*?)\\\)|\\\[(.*?)\\\]', plain, re.S)
for inline, display in math:
    tex = inline or display
    assert tex.count('{') == tex.count('}'), tex
    assert not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', tex), tex
    assert not re.search(r'\\q\\quad|(?<!\\)qquad', tex), tex
assert list(map(int, re.findall(r'\\tag\{16\.(\d+)\}', source))) == list(range(1, 56))
report = {'manuscript_sha256': hashlib.sha256(target.read_bytes()).hexdigest(),
          'static': {'math_segments':len(math),'unique_ids':len(ids),'numbered_equations':55},
          'viewports': [], 'figures': [], 'source_access_status':'Original German Born1926b acquired and all25pages viewed; translation retained as separate edition'}
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe', headless=True)
    report['browser_version'] = browser.version
    page = browser.new_page(viewport={'width':1440,'height':1000})
    errors = []
    page.on('pageerror', lambda error: errors.append(str(error)))
    page.goto(target.as_uri(), wait_until='load')
    page.evaluate('() => MathJax.startup.promise.then(() => undefined)')
    report['mathjax_config'] = page.evaluate('() => MathJax.config.tex.inlineMath')
    for width in [1440,390]:
        page.set_viewport_size({'width':width,'height':1000})
        result = page.evaluate('''() => ({width:innerWidth,
          math:document.querySelectorAll('mjx-container').length,
          mathErrors:[...document.querySelectorAll('mjx-merror,[data-mjx-error]')].map(x=>x.textContent),
          pageOverflow:document.documentElement.scrollWidth>innerWidth+1,
          documentWidth:document.documentElement.scrollWidth,
          imagesLoaded:[...document.images].every(i=>i.complete&&i.naturalWidth),
          overflowingElements:[...document.querySelectorAll('main *')].filter(x=>{let b=x.getBoundingClientRect();return b.right>innerWidth+2&&getComputedStyle(x.parentElement).overflowX!=='auto'}).slice(0,12).map(x=>({tag:x.tagName,cls:x.className})),
          figurePrefix:getComputedStyle(document.querySelector('figcaption'),'::before').content
        })''')
        report['viewports'].append(result)
        page.evaluate('scrollTo(0,0)')
        page.screenshot(path=str(root/f'research/ch16-opening-{width}.png'))
        for i, fig in enumerate(page.locator('figure').all(),1):
            fig.screenshot(path=str(root/f'research/ch16-figure-{i}-{width}.png'))
            if width == 390:
                fig.evaluate('(x)=>x.scrollLeft=x.scrollWidth')
                fig.screenshot(path=str(root/f'research/ch16-figure-{i}-390-right.png'))
                fig.evaluate('(x)=>x.scrollLeft=0')
    page.set_viewport_size({'width':1440,'height':1000})
    page.locator('details.solution').first.evaluate('(x)=>x.open=true')
    before = page.locator('details.solution').evaluate_all('(xs)=>xs.map(x=>x.open)')
    page.evaluate('''() => addEventListener('beforeprint',()=>{
      window.ch16PrintOpen=[...document.querySelectorAll('details.solution')].map(x=>x.open);
    })''')
    page.pdf(path=str(root/'research/ch16-print-check.pdf'),format='A4')
    at = page.evaluate('window.ch16PrintOpen')
    after = page.locator('details.solution').evaluate_all('(xs)=>xs.map(x=>x.open)')
    report['print'] = {'before':before,'at_print':at,'after':after,
                       'all_open_during_print':all(at),'restored':before==after}
    for name in ['ch16-ball.svg','ch16-low-energy.svg','ch16-hydrogen.svg']:
        page.goto((root/'figures'/name).as_uri(),wait_until='load')
        result = page.evaluate('''() => {
          let s=document.documentElement,v=s.viewBox.baseVal,b=s.getBBox();
          return {viewBox:[v.x,v.y,v.width,v.height],content:[b.x,b.y,b.width,b.height],
            clipped:b.x<v.x-1||b.y<v.y-1||b.x+b.width>v.x+v.width+1||b.y+b.height>v.y+v.height+1};
        }''')
        result['file']=name
        report['figures'].append(result)
    report['page_errors']=errors
    browser.close()
(root/'research/ch16-validation.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))
assert not errors
assert all(v['math']>800 and not v['mathErrors'] and not v['pageOverflow'] and v['imagesLoaded'] for v in report['viewports'])
assert report['print']['all_open_during_print'] and report['print']['restored']
assert not any(x['clipped'] for x in report['figures'])
