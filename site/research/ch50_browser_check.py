from pathlib import Path
from urllib.parse import unquote, urlparse
from hashlib import sha256
import json
import fitz
from playwright.sync_api import sync_playwright

ROOT=Path(__file__).resolve().parents[2]
HTML=ROOT/'book/chapters/ch50.html'
OUT=ROOT/'book/research'
RESULT={'chapter':'C50','html_sha256':sha256(HTML.read_bytes()).hexdigest(),'html_bytes':HTML.stat().st_size,'viewports':[]}

def local_target(href):
    u=urlparse(href)
    if u.scheme or not u.path: return None
    return (HTML.parent/unquote(u.path)).resolve()

with sync_playwright() as pw:
    browser=pw.chromium.launch(headless=True,executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe',args=['--allow-file-access-from-files'])
    for name,w,h in [('1440',1440,1000),('390',390,844)]:
        page=browser.new_page(viewport={'width':w,'height':h},device_scale_factor=1)
        errors=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.on('requestfailed',lambda r:errors.append(f'request failed: {r.url} {r.failure}'))
        page.goto(HTML.as_uri(),wait_until='load')
        page.evaluate('MathJax.startup.promise')
        page.evaluate('document.fonts.ready')
        data=page.evaluate('''()=>({title:document.title,width:innerWidth,documentWidth:document.documentElement.scrollWidth,bodyWidth:document.body.scrollWidth,mathContainers:document.querySelectorAll('mjx-container').length,displayMath:document.querySelectorAll('mjx-container[display="true"]').length,mathErrors:document.querySelectorAll('mjx-merror,[data-mml-node="merror"]').length,rawDelimiters:(document.body.innerText.match(/\\\\[()[\\]]/g)||[]).length,images:[...document.images].map(i=>({src:i.getAttribute('src'),ok:i.complete&&i.naturalWidth>0,width:i.naturalWidth})),anchors:[...document.querySelectorAll('a[href^="#"]')].map(a=>a.getAttribute('href')).filter(h=>!document.getElementById(h.slice(1))),details:document.querySelectorAll('details').length,figure_affordances:[...document.querySelectorAll('figure')].map(f=>({tabindex:f.getAttribute('tabindex'),role:f.getAttribute('role'),scrollWidth:f.scrollWidth,clientWidth:f.clientWidth,captionNumber:getComputedStyle(f.querySelector('figcaption'),'::before').content,scrollHint:f.querySelector('figcaption').innerText.includes('scroll horizontally')}))})''')
        data['page_errors']=errors
        missing=[]
        for href in page.locator('a').evaluate_all('(xs)=>xs.map(a=>a.getAttribute("href")).filter(Boolean)'):
            target=local_target(href)
            if target is not None and not target.exists(): missing.append(href)
        data['missing_local_files']=sorted(set(missing))
        page.locator('details').evaluate_all('(xs)=>xs.forEach(d=>d.open=true)')
        data['expanded_document_width']=page.evaluate('document.documentElement.scrollWidth')
        data['expanded_horizontal_overflow']=page.evaluate('document.documentElement.scrollWidth>innerWidth')
        if name=='390': page.screenshot(path=str(OUT/'ch50-expanded-390.png'),full_page=True)
        page.screenshot(path=str(OUT/f'ch50-screen-{name}.png'),full_page=True)
        for selector,file in [('figure img[src*="figure-spin"]','ch50-spin-view.png'),('figure img[src*="beta-model"]','ch50-beta-view.png'),('figure img[src*="figure-annihilation"]','ch50-annihilation-view.png')]:
            page.locator(selector).screenshot(path=str(OUT/file))
        RESULT['viewports'].append(data)
        page.close()
    page=browser.new_page(viewport={'width':1100,'height':900})
    page.goto(HTML.as_uri(),wait_until='load')
    page.evaluate('MathJax.startup.promise')
    page.locator('details').evaluate_all('(xs)=>xs.forEach((d,i)=>d.open=(i%2===0))')
    before=page.locator('details').evaluate_all('(xs)=>xs.map(d=>d.open)')
    page.evaluate('window.dispatchEvent(new Event("beforeprint"))')
    during=page.locator('details').evaluate_all('(xs)=>xs.map(d=>d.open)')
    page.emulate_media(media='print')
    print_colors=page.evaluate('''()=>({rootScheme:getComputedStyle(document.documentElement).colorScheme,htmlBackground:getComputedStyle(document.documentElement).backgroundColor,bodyBackground:getComputedStyle(document.body).backgroundColor,bodyColor:getComputedStyle(document.body).color})''')
    pdfbytes=page.pdf(format='A4',margin={'top':'12mm','bottom':'12mm','left':'10mm','right':'10mm'},print_background=True)
    page.evaluate('window.dispatchEvent(new Event("afterprint"))')
    page.emulate_media(media='screen')
    after=page.locator('details').evaluate_all('(xs)=>xs.map(d=>d.open)')
    pdfpath=OUT/'ch50-author-print.pdf';pdfpath.write_bytes(pdfbytes)
    doc=fitz.open(stream=pdfbytes,filetype='pdf')
    full='\n'.join(p.get_text() for p in doc)
    corner_samples=[]
    for idx in sorted(set([0,max(0,len(doc)//2),len(doc)-1])):
        pix=doc[idx].get_pixmap(matrix=fitz.Matrix(1,1),alpha=False)
        samples=[]
        for x,y in [(2,2),(pix.width-3,2),(2,pix.height-3),(pix.width-3,pix.height-3)]:
            k=(y*pix.width+x)*pix.n; samples.append(list(pix.samples[k:k+3]))
        corner_samples.append({'page':idx+1,'rgb':samples,'all_near_white':all(min(c)>245 for c in samples)})
    RESULT['print']={'pdf':'book/research/ch50-author-print.pdf','pages':len(doc),'print_computed_colors':print_colors,'page_corner_samples':corner_samples,'all_solutions_open_during_print':all(during),'mixed_states_restored':before==after,'before':before,'during_print':during,'after':after,'solution_sections_printed':full.count('Solution.'),'solutions_text_present':full.count('Solution.')==8 and all(x in full for x in ['spin-5','hemisphere','gain imbalance','Compton analyzing powers','CHSH']),'blank_pages':[i+1 for i,p in enumerate(doc) if len(p.get_text().strip())<20],'replacement_chars':full.count('\ufffd'),'pdf_sha256':sha256(pdfbytes).hexdigest()}
    browser.close()
RESULT['figure_manifest']=json.loads((OUT/'ch50-figure-manifest.json').read_text())
(OUT/'ch50-browser-check.json').write_text(json.dumps(RESULT,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps(RESULT,indent=2,ensure_ascii=False))
