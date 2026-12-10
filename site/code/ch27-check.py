"""C27 author static, MathJax, desktop/mobile and print validation."""
from pathlib import Path
from urllib.parse import urlsplit,unquote
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
import json,re,hashlib,collections,fitz
BASE=Path(__file__).resolve().parents[1];ch=BASE/'chapters/ch27.html'
html=ch.read_text(encoding='utf-8');soup=BeautifulSoup(html,'html.parser')
ids=[n['id'] for n in soup.select('[id]')];broken=[]
for n in soup.find_all(['a','img','script','link']):
    u=n.get('href') or n.get('src')
    if not u or urlsplit(u).scheme:continue
    path,_,anchor=u.partition('#');p=ch.parent/unquote(path) if path else ch
    if not p.exists():broken.append(u)
    elif anchor and p.suffix=='.html' and not BeautifulSoup(p.read_text(encoding='utf-8'),'html.parser').find(id=anchor):broken.append(u)
segments=re.findall(r'\\\((.*?)\\\)|\\\[(.*?)\\\]',html,re.S)
math_problems=[]
for i,parts in enumerate(segments):
    t=parts[0] or parts[1]
    if t.count('{')!=t.count('}') or re.search(r'[<>]',t):math_problems.append({'index':i,'segment':t})
tags=[int(n) for n in re.findall(r'\\tag\{27\.(\d+)\}',html)]
report={'sha256':hashlib.sha256(ch.read_bytes()).hexdigest(),'words_approx':len(soup.get_text(' ').split()),'sections':len(soup.select('h2')),'numbered_equations':tags,'math_segments':len(segments),'math_static_problems':math_problems,'duplicate_ids':[k for k,v in collections.Counter(ids).items() if v>1],'broken_local_links':broken,'viewports':[]}
with sync_playwright() as p:
    browser=p.chromium.launch(headless=True)
    for width in [1440,390]:
        page=browser.new_page(viewport={'width':width,'height':1000});errors=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.goto(ch.as_uri(),wait_until='load');page.evaluate('async()=>{await MathJax.startup.promise;await document.fonts.ready}')
        d=page.evaluate('''()=>({width:innerWidth,documentWidth:document.documentElement.scrollWidth,mathCount:document.querySelectorAll('mjx-container').length,mathErrors:[...document.querySelectorAll('mjx-merror')].map(x=>x.textContent),failedImages:[...document.images].filter(x=>!x.complete||!x.naturalWidth).map(x=>x.src)})''')
        for name,anchor in [('opening','local-count'),('proof','relaxed-minimizer'),('math','weyl-controlled'),('figure','fig-screening'),('phase','zero-phase')]:
            page.locator('#'+anchor).scroll_into_view_if_needed();page.screenshot(path=str(BASE/f'research/ch27-{name}-{width}.png'))
        d['print']=page.evaluate('''()=>{const a=[...document.querySelectorAll('.problem details')];a[0].open=true;a[2].open=true;const old=a.map(x=>x.open);dispatchEvent(new Event('beforeprint'));const expanded=a.every(x=>x.open);dispatchEvent(new Event('afterprint'));return {count:a.length,expanded,restored:a.every((x,i)=>x.open===old[i])}}''')
        d['pageErrors']=errors
        if width==1440:
            page.emulate_media(media='print');page.evaluate("dispatchEvent(new Event('beforeprint'))")
            page.pdf(path=str(BASE/'research/ch27-print.pdf'),format='A4',print_background=False,margin={k:'15mm' for k in ['top','bottom','left','right']})
            page.evaluate("dispatchEvent(new Event('afterprint'))")
        report['viewports'].append(d);page.close()
    browser.close()
doc=fitz.open(BASE/'research/ch27-print.pdf');report['print_pages']=len(doc)
doc[0].get_pixmap(matrix=fitz.Matrix(1,1)).save(BASE/'research/ch27-print-first.png')
solutions=[i for i,p in enumerate(doc) if 'Problem27.5' in p.get_text()]
if solutions:doc[solutions[0]].get_pixmap(matrix=fitz.Matrix(1,1)).save(BASE/'research/ch27-print-solutions.png')
(BASE/'research/ch27-check-results.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print(json.dumps(report,indent=2))
assert not broken and not math_problems and not report['duplicate_ids']
assert tags==list(range(1,len(tags)+1))
for d in report['viewports']:
    assert d['documentWidth']<=d['width'] and not d['mathErrors'] and not d['failedImages'] and not d['pageErrors']
    assert d['print']['count']==8 and d['print']['expanded'] and d['print']['restored']
