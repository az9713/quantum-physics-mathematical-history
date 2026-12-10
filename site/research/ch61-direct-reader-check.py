"""Allowed C61 readers only; never opens the five refused chapter resources."""
from pathlib import Path
import json,hashlib,fitz
from playwright.sync_api import sync_playwright
B=Path(__file__).resolve().parents[1]
NAMES=['chapters/ch61.html','bridges/ch61-causal-proof.html']
report=[]
with sync_playwright() as pw:
 browser=pw.chromium.launch()
 for name in NAMES:
  p=B/name;row={'document':name,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
  page=browser.new_page(viewport={'width':1440,'height':1000})
  errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  page.goto(p.as_uri(),wait_until='load')
  page.evaluate("async()=>{if(window.MathJax?.startup?.promise)await MathJax.startup.promise;await document.fonts.ready}")
  row['solutions']=page.evaluate("""()=>{
   const ds=[...document.querySelectorAll('details.solution')];
   ds.forEach((d,i)=>d.open=i%2===0);const states=ds.map(d=>d.open);
   dispatchEvent(new Event('beforeprint'));
   const expanded=ds.every(d=>d.open);
   dispatchEvent(new Event('afterprint'));
   return {count:ds.length,expanded,restored:ds.every((d,i)=>d.open===states[i])}
  }""")
  assert row['solutions']['expanded'] and row['solutions']['restored']
  page.set_viewport_size({'width':718,'height':1000})
  page.emulate_media(media='print')
  page.evaluate("dispatchEvent(new Event('beforeprint'))")
  row['print_math_overflow']=page.evaluate("""()=>[...document.querySelectorAll('mjx-container[display="true"]')].filter(x=>x.scrollWidth>x.clientWidth+2).map(x=>({text:x.textContent.slice(0,100),width:x.scrollWidth,available:x.clientWidth}))""")
  pdf=B/'research'/('ch61-direct-'+p.stem+'.pdf')
  page.pdf(path=str(pdf),format='A4',margin={'top':'12mm','bottom':'12mm','left':'10mm','right':'10mm'},print_background=False)
  page.evaluate("dispatchEvent(new Event('afterprint'))")
  doc=fitz.open(pdf);row['print_pages']=len(doc);row['empty_pages']=[];row['outside_text']=[]
  for i,pg in enumerate(doc):
   if not pg.get_text().strip():row['empty_pages'].append(i+1)
   for w in pg.get_text('words'):
    if w[0]<20 or w[2]>pg.rect.width-20 or w[1]<15 or w[3]>pg.rect.height-15:
     row['outside_text'].append({'page':i+1,'word':w[4]})
  if name.startswith('chapters/'):
   text='\n'.join(pg.get_text() for pg in doc)
   assert all('Problem '+str(i) in text for i in range(1,7))
   for anchor in ['Canonical transport','Counterterms and nonsingular','The signs in the Ward']:
    assert anchor in text,anchor
  for i in sorted({0,len(doc)//2,len(doc)-1}):
   doc[i].get_pixmap(matrix=fitz.Matrix(1,1)).save(str(B/'research'/f'ch61-direct-{p.stem}-p{i+1}.png'))
  row['page_errors']=errors
  assert not row['outside_text'] and not row['empty_pages'] and not errors,row
  report.append(row);page.close()
 browser.close()
(B/'reviews/ch61-direct-reader-check.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
assert all(not x['print_math_overflow'] for x in report),report
print(json.dumps(report))
