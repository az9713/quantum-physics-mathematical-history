"""Rendered notation audit of complete chapters; no scientific-proof verdict."""
from pathlib import Path
import hashlib,json,fitz
from playwright.sync_api import sync_playwright
B=Path(__file__).resolve().parents[1]
ids=list(range(1,32))+[33,34,37,41]
paths=[B/'chapters'/f'ch{i:02}.html' for i in ids]+[B/'chapters/ch11-s01.html']
report={'scope':'Rendered MathJax including red unsupported-command output, document fit and image loading. Explicit full manuscripts only; no proof/source-completeness inference.','stylesheet_sha256':hashlib.sha256((B/'book.css').read_bytes()).hexdigest(),'documents':[]}
with sync_playwright() as pw:
 browser=pw.chromium.launch()
 for p in paths:
  start_hash=hashlib.sha256(p.read_bytes()).hexdigest()
  row={'document':p.relative_to(B).as_posix(),'html_sha256':start_hash,'viewports':[]}
  for width in [1440,390]:
   page=browser.new_page(viewport={'width':width,'height':1000})
   errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
   page.goto(p.as_uri(),wait_until='load')
   page.evaluate("""async()=>{if(window.MathJax?.startup?.promise)await MathJax.startup.promise;await document.fonts.ready;for(const i of document.images){i.loading='eager';if(!i.complete)await new Promise(r=>{i.onload=r;i.onerror=r})}}""")
   dat=page.evaluate("""()=>({documentWidth:document.documentElement.scrollWidth,mathCount:document.querySelectorAll('mjx-container').length,mathErrors:[...document.querySelectorAll('mjx-merror,[data-mml-node="merror"]')].map(x=>x.textContent),redMathNodes:[...document.querySelectorAll('mjx-container [fill="red"],mjx-container [stroke="red"]')].map(x=>x.outerHTML.slice(0,350)),failedImages:[...document.images].filter(x=>!x.complete||!x.naturalWidth).map(x=>x.src)})""")
   dat.update(viewport=width,pageErrors=errors)
   if p.stem=='ch24' and width==1440:
    page.emulate_media(media='print')
    page.evaluate("dispatchEvent(new Event('beforeprint'))")
    dat['printedSummaryColors']=page.evaluate("()=>[...document.querySelectorAll('details>summary')].map(x=>({label:x.textContent.trim(),color:getComputedStyle(x).color}))")
    pdf=B/'research/root-print-contrast-ch24.pdf'
    page.pdf(path=str(pdf),format='A4',margin={'top':'15mm','bottom':'15mm','left':'15mm','right':'15mm'})
    page.evaluate("dispatchEvent(new Event('afterprint'))")
    d=fitz.open(pdf);dat['printPages']=len(d)
    for i,leaf in enumerate(d):
     if 'Complete solution' in leaf.get_text():
      leaf.get_pixmap(matrix=fitz.Matrix(1,1)).save(B/'research/root-print-contrast-solution.png')
      dat['inspected_solution_candidate_pdf_page']=i+1
      break
   row['viewports'].append(dat);page.close()
  row['stable_html_during_check']=start_hash==hashlib.sha256(p.read_bytes()).hexdigest()
  report['documents'].append(row)
  (B/'reviews/root-math-render-audit.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
  print(p.name,'stable',row['stable_html_during_check'],[(v['viewport'],v['mathCount'],len(v['redMathNodes']),len(v['mathErrors']),v['documentWidth']) for v in row['viewports']],flush=True)
 browser.close()
failures=[]
for r in report['documents']:
 if not r['stable_html_during_check']:failures.append([r['document'],'changed during check'])
 for v in r['viewports']:
  if v['documentWidth']>v['viewport'] or v['mathErrors'] or v['redMathNodes'] or v['failedImages'] or v['pageErrors']:failures.append([r['document'],v])
  if 'printedSummaryColors' in v and any(x['color']!='rgb(17, 17, 17)' for x in v['printedSummaryColors']):failures.append([r['document'],'print summary color'])
report['failures']=failures
report['passed']=not failures
(B/'reviews/root-math-render-audit.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print('PASS' if not failures else 'FINDINGS',len(paths),'documents',len(failures),'issues')
