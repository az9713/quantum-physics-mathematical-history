from pathlib import Path
from urllib.parse import urlsplit,unquote
from collections import Counter
import hashlib,json
import fitz
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
base=Path(__file__).resolve().parents[1]
target=base/'chapters'/'ch01-s02.html'
soup=BeautifulSoup(target.read_text(encoding='utf-8'),'html.parser')
ids=Counter(e['id'] for e in soup.select('[id]'))
broken=[]
for e in soup.select('a[href],link[href],script[src],img[src]'):
 raw=e.get('href') or e.get('src');u=urlsplit(raw)
 if u.scheme or u.netloc:continue
 q=(target.parent/unquote(u.path)).resolve() if u.path else target.resolve()
 if not q.exists():broken.append(raw)
 elif u.fragment and q.suffix=='.html':
  if not BeautifulSoup(q.read_text(encoding='utf-8'),'html.parser').find(id=unquote(u.fragment)):broken.append(raw)
report={'sha256':hashlib.sha256(target.read_bytes()).hexdigest(),'broken_local':broken,'duplicate_ids':[k for k,v in ids.items() if v>1],'viewports':[]}
with sync_playwright() as pw:
 browser=pw.chromium.launch()
 for width in (1440,390):
  page=browser.new_page(viewport={'width':width,'height':1000});errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  page.goto(target.as_uri(),wait_until='load')
  page.evaluate('''async()=>{if(window.MathJax?.startup?.promise)await MathJax.startup.promise;await document.fonts.ready}''')
  dat=page.evaluate('''()=>({documentWidth:document.documentElement.scrollWidth,mathCount:document.querySelectorAll('mjx-container').length,mathErrors:[...document.querySelectorAll('mjx-merror,[data-mml-node="merror"]')].map(e=>e.textContent),redMath:[...document.querySelectorAll('mjx-container [fill="red"],mjx-container [stroke="red"]')].length})''')
  dat.update(viewport=width,pageErrors=errors)
  if width==1440:
   ds=page.locator('details.solution');n=ds.count()
   for i in range(n):ds.nth(i).evaluate('(d,v)=>d.open=v',i%2==0)
   before=ds.evaluate_all('(xs)=>xs.map(d=>d.open)')
   page.evaluate('dispatchEvent(new Event("beforeprint"))')
   expanded=ds.evaluate_all('(xs)=>xs.every(d=>d.open)')
   page.emulate_media(media='print')
   pdf=base/'research'/'corpus-planck-luna-ch01-s02-reader-print.pdf'
   page.pdf(path=str(pdf),format='A4',margin={'top':'12mm','bottom':'12mm','left':'10mm','right':'10mm'},print_background=True)
   page.evaluate('dispatchEvent(new Event("afterprint"))')
   restored=ds.evaluate_all('(xs,b)=>xs.every((d,i)=>d.open===b[i])',before)
   doc=fitz.open(pdf);txt='\n'.join(pg.get_text() for pg in doc)
   phrases=['The phase-energy relation','A single oscillator has','For each output']
   dat['print']={'solutionCount':n,'initial':before,'allOpenedBeforePrint':expanded,'restoredAfterPrint':restored,'pages':len(doc),'allSolutionTextPresent':all(x in txt for x in phrases),'pdf_sha256':hashlib.sha256(pdf.read_bytes()).hexdigest()}
  report['viewports'].append(dat);page.close()
 browser.close()
out=base/'research'/'corpus-planck-luna-ch01-s02-reader-check.json'
out.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))
assert not broken and not report['duplicate_ids']
for d in report['viewports']:
 assert d['documentWidth']<=d['viewport'] and not d['mathErrors'] and not d['redMath'] and not d['pageErrors'],d
 if d['viewport']==1440:assert d['print']['allOpenedBeforePrint'] and d['print']['restoredAfterPrint'] and d['print']['allSolutionTextPresent'],d
print('PASS: 1440/390 render, MathJax, local links, mixed print restoration, and actual PDF solution text; this does not certify source/math completeness.')
