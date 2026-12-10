"""C42 author presentation checks, separate from independent acceptance."""
from pathlib import Path
import re
import json
import hashlib
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
TARGET=ROOT/'chapters/ch42.html'
src=TARGET.read_text(encoding='utf-8')
soup=BeautifulSoup(src,'html.parser')
ids=[x['id'] for x in soup.select('[id]')]
assert len(ids)==len(set(ids))
assert not re.search(r'[\x00-\x08\x0b\x0c\x0e-\x1f]',src)
assert not any(x in src for x in ['\u00c2\u00b7','\u00e2\u20ac','\u00e2\u02c6']), 'Mojibake'
for a,b in [(r'\(',r'\)'),(r'\[',r'\]')]:assert src.count(a)==src.count(b),(a,b)
math=re.findall(r'\\\((.*?)\\\)|\\\[(.*?)\\\]',src,re.S)
for a,b in math:
    tex=a or b
    assert tex.count('{')==tex.count('}'),tex
assert re.findall(r'\\tag\{42\.(\d+)\}',src)==[str(i) for i in range(1,65)]
broken=[]
for el in soup.select('[href], [src]'):
    link=el.get('href',el.get('src',''))
    if link.startswith(('https://','http://')):continue
    path,_,anchor=link.partition('#')
    dest=(TARGET.parent/path).resolve() if path else TARGET
    if not dest.exists():broken.append(link)
    elif anchor and dest.suffix=='.html':
        if not BeautifulSoup(dest.read_text(encoding='utf-8'),'html.parser').find(id=anchor):broken.append(link)
assert not broken,broken
report={'manuscript_sha256':hashlib.sha256(TARGET.read_bytes()).hexdigest(),'static':{'ids':len(ids),'math_segments':len(math),'numbered_equations':64,'broken_local_links':broken},'viewports':[],'figures':[]}
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe',headless=True)
    page=browser.new_page(viewport={'width':1440,'height':1000})
    errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.goto(TARGET.as_uri(),wait_until='load')
    page.evaluate('() => MathJax.startup.promise.then(() => undefined)')
    for width in [1440,390]:
        page.set_viewport_size({'width':width,'height':1000})
        result=page.evaluate('''() => ({width:innerWidth,documentWidth:document.documentElement.scrollWidth,
        overflow:document.documentElement.scrollWidth>innerWidth+1,
        math:document.querySelectorAll('mjx-container').length,
        mathErrors:[...document.querySelectorAll('mjx-merror,[data-mjx-error],mjx-container [fill=red]')].map(x=>x.textContent),
        imagesLoaded:[...document.images].every(i=>i.complete&&i.naturalWidth),
        figurePrefix:getComputedStyle(document.querySelector('figcaption'),'::before').content})''')
        report['viewports'].append(result)
        page.evaluate('scrollTo(0,0)')
        page.screenshot(path=str(ROOT/f'research/ch42-opening-{width}.png'))
        for i,f in enumerate(page.locator('figure').all(),1):
            f.screenshot(path=str(ROOT/f'research/ch42-figure-{i}-{width}.png'))
            if width==390:
                f.evaluate('(x)=>x.scrollLeft=x.scrollWidth')
                f.screenshot(path=str(ROOT/f'research/ch42-figure-{i}-390-right.png'))
                f.evaluate('(x)=>x.scrollLeft=0')
    page.set_viewport_size({'width':1440,'height':1000})
    page.locator('details.solution').first.evaluate('(x)=>x.open=true')
    before=page.locator('details.solution').evaluate_all('(xs)=>xs.map(x=>x.open)')
    page.evaluate('''() => addEventListener('beforeprint',()=>{window.ch42AtPrint=[...document.querySelectorAll('details.solution')].map(x=>x.open)})''')
    page.pdf(path=str(ROOT/'research/ch42-print-check.pdf'),format='A4')
    during=page.evaluate('window.ch42AtPrint')
    after=page.locator('details.solution').evaluate_all('(xs)=>xs.map(x=>x.open)')
    report['print']={'before':before,'during':during,'after':after,'all_open':all(during),'restored':before==after}
    for name in ['radial','correlation','longitudinal']:
        f=ROOT/f'figures/ch42-{name}.svg';page.goto(f.as_uri(),wait_until='load')
        item=page.evaluate('''() => {let s=document.documentElement,v=s.viewBox.baseVal,b=s.getBBox();return {viewBox:[v.x,v.y,v.width,v.height],content:[b.x,b.y,b.width,b.height],clipped:b.x<v.x-1||b.y<v.y-1||b.x+b.width>v.x+v.width+1||b.y+b.height>v.y+v.height+1}}''')
        item['path']=str(f.relative_to(ROOT));report['figures'].append(item)
        # Actual figure image screenshots were captured in their HTML host above.
        # Standalone SVG geometry is checked here without a full-page bitmap call.
    report['page_errors']=errors;report['browser_version']=browser.version;browser.close()
(ROOT/'research/ch42-validation.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print(json.dumps(report,indent=2))
assert not errors
assert all(not x['overflow'] and not x['mathErrors'] and x['imagesLoaded'] and x['math']>600 for x in report['viewports'])
assert report['print']['all_open'] and report['print']['restored']
assert not any(x['clipped'] for x in report['figures'])
