"""Executed reader integration check; does not certify scientific completeness."""
from pathlib import Path
from urllib.parse import urlsplit,unquote
from collections import Counter
import hashlib,json,fitz,sys
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
B=Path(__file__).resolve().parents[1]
names=['index.html','bibliography.html','plan.html','prologue.html','lives/bose.html','chapters/ch22.html','chapters/ch25.html']
names=sys.argv[1:] or names
blocked={'chapters/ch43.html','chapters/ch44.html','chapters/ch46.html','chapters/ch55.html','chapters/ch60.html'}
for name in names:
 target=(B/name).resolve()
 assert target.is_relative_to(B.resolve()),'Reader target must stay within the book.'
 assert target.relative_to(B.resolve()).as_posix().lower() not in blocked,'Explicit preview refusal; do not render this resource.'
report={'scope':'Local reference/fragment validity, rendered math, document fit, images, print state; no independent science claim','documents':[]}
cache={}
def soup(p):
 p=p.resolve()
 if p not in cache:cache[p]=BeautifulSoup(p.read_text(encoding='utf-8'),'html.parser')
 return cache[p]
with sync_playwright() as pw:
 browser=pw.chromium.launch()
 for name in names:
  p=B/name;s=soup(p);ids=Counter(x['id'] for x in s.select('[id]'))
  broken=[]
  for e in s.select('a[href],link[href],script[src],img[src]'):
   raw=e.get('href') or e.get('src');u=urlsplit(raw)
   if u.scheme or u.netloc:continue
   q=(p.parent/unquote(u.path)).resolve() if u.path else p.resolve()
   if not q.exists():broken.append(raw)
   elif u.fragment and q.suffix=='.html' and not soup(q).find(id=unquote(u.fragment)):broken.append(raw)
  row={'document':name,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'broken_local_links':broken,'duplicate_ids':[k for k,v in ids.items() if v>1],'viewports':[]}
  for width in [1440,390]:
   page=browser.new_page(viewport={'width':width,'height':1000})
   errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
   page.goto(p.as_uri(),wait_until='load')
   page.evaluate("""async()=>{if(window.MathJax?.startup?.promise)await MathJax.startup.promise;await document.fonts.ready;for(const i of document.images){i.loading='eager';if(!i.complete)await new Promise(r=>{i.onload=r;i.onerror=r})}}""")
   dat=page.evaluate("""()=>({documentWidth:document.documentElement.scrollWidth,mathCount:document.querySelectorAll('mjx-container').length,mathErrors:[...document.querySelectorAll('mjx-merror,[data-mml-node="merror"]')].map(x=>x.textContent),redMathNodes:[...document.querySelectorAll('mjx-container [fill="red"],mjx-container [stroke="red"]')].map(x=>x.outerHTML.slice(0,350)),failedImages:[...document.images].filter(x=>!x.complete||!x.naturalWidth).map(x=>x.src)})""")
   dat.update(viewport=width,pageErrors=errors)
   page.screenshot(path=str(B/'research'/f'root-reader-{p.stem}-{width}.png'))
   if name=='prologue.html':
    page.locator('#huygens-title').scroll_into_view_if_needed()
    page.screenshot(path=str(B/'research'/f'root-reader-p00-document-{width}.png'))
   if name=='chapters/ch22.html':
    page.locator('#dirac-original-observables').scroll_into_view_if_needed()
    page.screenshot(path=str(B/'research'/f'root-reader-ch22-addition-{width}.png'))
   dat['printState']=page.evaluate("""()=>{
 const ds=[...document.querySelectorAll('.problem details')];
 if(!ds.length)return {count:0};
 ds[0].open=true;const before=ds.map(d=>d.open);
 dispatchEvent(new Event('beforeprint'));const expanded=ds.every(d=>d.open);
 dispatchEvent(new Event('afterprint'));
 return {count:ds.length,expanded,restored:ds.every((d,i)=>d.open===before[i])};}""")
   if width==1440 and name in ['prologue.html','chapters/ch22.html','chapters/ch24.html','chapters/ch25.html']:
    page.emulate_media(media='print');page.evaluate("dispatchEvent(new Event('beforeprint'))")
    pdf=B/'research'/f'root-reader-{p.stem}-print.pdf'
    page.pdf(path=str(pdf),format='A4',margin={'top':'15mm','bottom':'15mm','left':'15mm','right':'15mm'})
    page.evaluate("dispatchEvent(new Event('afterprint'))")
    doc=fitz.open(pdf);dat['printPages']=len(doc)
    for ix in [0,len(doc)-2]:
     doc[ix].get_pixmap(matrix=fitz.Matrix(1,1)).save(str(B/'research'/f'root-reader-{p.stem}-print-page{ix+1}.png'))
   row['viewports'].append(dat)
   page.close()
  report['documents'].append(row)
  print(name,len(broken),row['duplicate_ids'],[(x['viewport'],x['documentWidth'],x['mathCount'],len(x['mathErrors']),len(x['failedImages'])) for x in row['viewports']],flush=True)
 browser.close()
(B/'reviews'/('root-reader-integration-current.json' if sys.argv[1:] else 'root-reader-integration.json')).write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
for r in report['documents']:
 assert not r['broken_local_links'] and not r['duplicate_ids'],r['document']
 for d in r['viewports']:
  assert d['documentWidth']<=d['viewport'] and not d['mathErrors'] and not d['redMathNodes'] and not d['failedImages'] and not d['pageErrors'],(r['document'],d)
  if d['printState']['count']:assert d['printState']['expanded'] and d['printState']['restored']
print('PASS: listed reader documents; review/source scope remains separate.')
