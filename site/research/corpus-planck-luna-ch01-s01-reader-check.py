from pathlib import Path
from urllib.parse import urlsplit, unquote
from collections import Counter
import hashlib, json
import fitz
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
BASE = Path(__file__).resolve().parents[1]
TARGET = BASE / 'chapters' / 'ch01-s01.html'
REPORT = BASE / 'research' / 'corpus-planck-luna-ch01-s01-reader-check.json'
HTML = BeautifulSoup(TARGET.read_text(encoding='utf-8'), 'html.parser')
IDS = Counter(e['id'] for e in HTML.select('[id]'))
broken=[]
for e in HTML.select('a[href],link[href],script[src],img[src]'):
    u=urlsplit(e.get('href') or e.get('src'))
    if u.scheme or u.netloc: continue
    q=(TARGET.parent/unquote(u.path)).resolve() if u.path else TARGET.resolve()
    if not q.exists(): broken.append((e.get('href') or e.get('src'), 'missing file'))
    elif u.fragment and q.suffix=='.html':
        s=BeautifulSoup(q.read_text(encoding='utf-8'),'html.parser')
        if not s.find(id=unquote(u.fragment)): broken.append((e.get('href') or e.get('src'), 'missing fragment'))
report={'html_sha256':hashlib.sha256(TARGET.read_bytes()).hexdigest(),'broken_local':broken,'duplicate_ids':[k for k,v in IDS.items() if v>1],'viewports':[]}
with sync_playwright() as pw:
    browser=pw.chromium.launch()
    for width in (1440,390):
        page=browser.new_page(viewport={'width':width,'height':1000})
        errors=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.goto(TARGET.as_uri(),wait_until='load')
        page.evaluate("""async()=>{if(window.MathJax?.startup?.promise)await MathJax.startup.promise;await document.fonts.ready;for(const i of document.images){i.loading='eager';if(!i.complete)await new Promise(r=>{i.onload=r;i.onerror=r})}}""")
        d=page.evaluate("""()=>({documentWidth:document.documentElement.scrollWidth,mathCount:document.querySelectorAll('mjx-container').length,mathErrors:[...document.querySelectorAll('mjx-merror,[data-mml-node=\\"merror\\"]')].map(x=>x.textContent),rawDelimiters:document.body.innerText.match(/\\\\\\(|\\\\\\[|\\\\\\]|\\\\\\)/g)||[],failedImages:[...document.images].filter(x=>!x.complete||!x.naturalWidth).map(x=>x.src)})""")
        d.update(viewport=width,pageErrors=errors)
        page.screenshot(path=str(BASE/'research'/f'corpus-planck-luna-ch01-s01-reader-{width}.png'),full_page=True)
        if width==1440:
            page.locator('#fig-emission-model').screenshot(path=str(BASE/'research'/'corpus-planck-luna-ch01-s01-figure-render-1440.png'))
        if width==1440:
            details=page.locator('.problem details')
            n=details.count()
            for i in range(n): page.locator('.problem details').nth(i).evaluate('(d,i)=>d.open=(i%2===0)',i)
            before=page.locator('.problem details').evaluate_all('(ds)=>ds.map(d=>d.open)')
            page.evaluate('dispatchEvent(new Event("beforeprint"))')
            expanded=page.locator('.problem details').evaluate_all('(ds)=>ds.every(d=>d.open)')
            page.evaluate('dispatchEvent(new Event("afterprint"))')
            restored=page.locator('.problem details').evaluate_all('(ds,b)=>ds.every((d,i)=>d.open===b[i])',before)
            d['mixedPrintState']={'count':n,'before':before,'expanded':expanded,'restored':restored}
            for i in range(n): page.locator('.problem details').nth(i).evaluate('(d)=>d.open=false')
            page.emulate_media(media='print')
            page.evaluate('dispatchEvent(new Event("beforeprint"))')
            pdf=BASE/'research'/'corpus-planck-luna-ch01-s01-reader-print.pdf'
            page.pdf(path=str(pdf),format='A4',margin={'top':'15mm','bottom':'15mm','left':'15mm','right':'15mm'},print_background=True)
            page.evaluate('dispatchEvent(new Event("afterprint"))')
            doc=fitz.open(pdf)
            txt='\n'.join(p.get_text() for p in doc)
            d['print']={'pages':len(doc),'allSolutionsText':all(t in txt for t in ['The mean band index','Equation (S01.16) gives','half element'])}
        report['viewports'].append(d)
        page.close()
    browser.close()
REPORT.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))
assert not broken and not report['duplicate_ids']
for d in report['viewports']:
    assert d['documentWidth']<=d['viewport'] and not d['mathErrors'] and not d['rawDelimiters'] and not d['failedImages'] and not d['pageErrors'],d
    if d['viewport']==1440:
        assert d['mixedPrintState']['expanded'] and d['mixedPrintState']['restored'],d
        assert d['print']['allSolutionsText'],d
print('PASS: C01-S01 local render, math, mobile fit, links, and print checks; scientific completeness not implied.')

