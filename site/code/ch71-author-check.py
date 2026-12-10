from __future__ import annotations
import hashlib, json, re, sys
from pathlib import Path
from urllib.parse import unquote
from html.parser import HTMLParser
from playwright.sync_api import sync_playwright
import fitz
ROOT=Path(__file__).resolve().parents[1]
HTML=ROOT/'chapters'/'ch71.html'
OUT=ROOT/'research'
REV=ROOT/'reviews'
CHROME=Path(r'C:\Program Files\Google\Chrome\Application\chrome.exe')
class Links(HTMLParser):
    def __init__(self): super().__init__(); self.ids=[]; self.links=[]
    def handle_starttag(self,tag,attrs):
        d=dict(attrs)
        if 'id' in d:self.ids.append(d['id'])
        if tag=='a' and 'href' in d:self.links.append(d['href'])
raw=HTML.read_text('utf-8')
sha=hashlib.sha256(HTML.read_bytes()).hexdigest()
parser=Links();parser.feed(raw)
dup_ids=sorted({x for x in parser.ids if parser.ids.count(x)>1})
missing=[]
for href in parser.links:
    if href.startswith('#') and href[1:] not in parser.ids: missing.append(href)
    elif not href.startswith(('https://','http://','mailto:','#')):
        target=unquote(href.split('#')[0])
        if target and not (HTML.parent/target).resolve().exists(): missing.append(href)
# Only Tex commands outside delimiters indicate accidental literal TeX leakage.
plain=re.sub(r'\\\[.*?\\\]|\\\(.*?\\\)',' ',raw,flags=re.S)
raw_tex=sorted(set(re.findall(r'\\(?:[A-Za-z]+|[,;!])',plain)))
assert not dup_ids,dup_ids
assert not missing,missing
assert not raw_tex,raw_tex
assert raw.count(r'\(')==raw.count(r'\)')
assert raw.count(r'\[')==raw.count(r'\]')
assert len(re.findall(r'<details\b',raw))==5
report={'sha256':sha,'local_duplicate_ids':dup_ids,'missing_local_links':missing,'raw_tex_commands_outside_math':raw_tex,'source_inline_delimiters':[raw.count(r'\('),raw.count(r'\)')],'source_display_delimiters':[raw.count(r'\['),raw.count(r'\]')],'solutions':5,'viewports':{},'print':{}}
errors=[]
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=str(CHROME),headless=True,args=['--allow-file-access-from-files'])
    page=browser.new_page(viewport={'width':1440,'height':1000},device_scale_factor=1)
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('requestfailed',lambda r: errors.append('requestfailed:'+r.url))
    page.goto(HTML.as_uri(),wait_until='load',timeout=60000)
    page.evaluate('async()=>{await MathJax.startup.promise; await document.fonts.ready}')
    for width,height,name in [(1440,1000,'desktop'),(390,844,'mobile')]:
        page.set_viewport_size({'width':width,'height':height})
        page.wait_for_timeout(150)
        data=page.evaluate('''()=>({viewport:innerWidth,doc:document.documentElement.scrollWidth,body:document.body.scrollWidth,math:document.querySelectorAll('mjx-container').length,errors:document.querySelectorAll('mjx-container[mjx-error],.merror').length,images:[...document.images].map(i=>({src:i.currentSrc,complete:i.complete,naturalWidth:i.naturalWidth})),literalDelimiters:[...document.querySelectorAll('body *')].filter(e=>e.children.length===0&&/[\\\\]\\\\[|\\\\\\\\\\\\(|\\\\\\\\\\\\)]/.test(e.textContent||'')).map(e=>e.textContent).slice(0,10),overflowMath:[...document.querySelectorAll('.c71-eq mjx-container[display="true"]')].filter(e=>e.scrollWidth>e.clientWidth+2).map(e=>({scroll:e.scrollWidth,client:e.clientWidth,focus:e.parentElement.tabIndex})),figure:(()=>{let f=document.querySelector('figure.c71-wide');return {scroll:f.scrollWidth,client:f.clientWidth,tabIndex:f.tabIndex,maxScroll:f.scrollWidth-f.clientWidth}})()})''')
        report['viewports'][name]=data
        page.screenshot(path=str(REV/f'ch71-author-{name}.png'),full_page=True)
        if name=='mobile':
            page.locator('figure.c71-wide').evaluate('(f)=>f.scrollLeft=f.scrollWidth')
            report['viewports'][name]['figure']['rightEdgeReached']=page.locator('figure.c71-wide').evaluate('(f)=>f.scrollLeft+f.clientWidth>=f.scrollWidth-1')
            page.locator('figure.c71-wide').screenshot(path=str(REV/'ch71-author-figure-right-mobile.png'))
    states=[True,False,True,False,True]
    page.evaluate('''states=>document.querySelectorAll('details').forEach((d,i)=>d.open=states[i])''',states)
    page.evaluate("dispatchEvent(new Event('beforeprint'))")
    during=page.locator('details[open]').count()
    after=page.evaluate("dispatchEvent(new Event('afterprint')); [...document.querySelectorAll('details')].map(d=>d.open)")
    page.evaluate('''states=>document.querySelectorAll('details').forEach((d,i)=>d.open=states[i])''',states)
    page.evaluate('document.querySelectorAll(\"details\").forEach(d=>d.open=true)')
    page.emulate_media(media='print')
    pdf=page.pdf(path=str(REV/'ch71-author-print.pdf'),format='A4',print_background=True,prefer_css_page_size=True)
    page.emulate_media(media='screen')
    report['print']={'pdf':str(REV/'ch71-author-print.pdf'),'bytes':len(pdf),'details_open_during_print':during,'restored_states':after}
    browser.close()
report['page_errors']=errors
pdfdoc=fitz.open(REV/'ch71-author-print.pdf')
pdftext='\n'.join(pg.get_text() for pg in pdfdoc)
report['print'].update({'pages':len(pdfdoc),'solution_labels':len(re.findall(r'(?m)^Solution$',pdftext,re.I)),'text_chars':len(pdftext)})
assert not errors,errors
assert all(v['doc']==v['viewport'] for v in report['viewports'].values()),report['viewports']
assert all(v['errors']==0 for v in report['viewports'].values()),report['viewports']
assert all(all(m['focus']>=0 for m in v['overflowMath']) for v in report['viewports'].values()),report['viewports']
assert report['viewports']['mobile']['figure']['tabIndex']==0 and report['viewports']['mobile']['figure']['rightEdgeReached'],report['viewports']['mobile']['figure']
assert all(all(i['complete'] and i['naturalWidth']>0 for i in v['images']) for v in report['viewports'].values())
assert during==5 and after==states, (during,after)
assert report['print']['solution_labels']==5,report['print']
(OUT/'ch71-author-checks.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print(json.dumps(report,indent=2))


