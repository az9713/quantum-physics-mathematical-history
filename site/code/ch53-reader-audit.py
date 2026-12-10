from playwright.sync_api import sync_playwright
from pathlib import Path
import hashlib,json
root=Path('book').resolve(); reports={}
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe',headless=True)
 for n in (53,):
  path=root/'chapters'/f'ch{n}.html'; row={'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'views':{}};reports[str(n)]=row
  for w in (1440,390):
   page=b.new_page(viewport={'width':w,'height':900},device_scale_factor=1); errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto(path.as_uri(),wait_until='load');page.evaluate('MathJax.startup.promise');page.evaluate("Promise.all([...document.images].map(i=>{i.loading='eager';return i.decode().catch(()=>null)}))");page.wait_for_timeout(500)
   info=page.evaluate('''()=>({width:innerWidth,docWidth:document.documentElement.scrollWidth,math:document.querySelectorAll('mjx-container').length,mathErrors:document.querySelectorAll('mjx-merror').length,brokenImages:[...document.images].filter(x=>!x.complete||x.naturalWidth===0).map(x=>x.src),details:document.querySelectorAll('details').length})''');info['pageErrors']=errors;page.screenshot(path=str(root/'research'/f'ch{n}-reader-{w}.png'),full_page=True);row['views'][str(w)]=info
   if w==390:
    before=page.evaluate('''()=>[...document.querySelectorAll('details')].map((d,i)=>(d.open=i%2===0,d.open))''');page.emulate_media(media='print');page.evaluate("window.dispatchEvent(new Event('beforeprint'))");during=page.evaluate("[...document.querySelectorAll('details')].map(d=>({open:d.open,visible:!!d.querySelector('p').getClientRects().length}))");page.evaluate("window.dispatchEvent(new Event('afterprint'))");after=page.evaluate("[...document.querySelectorAll('details')].map(d=>d.open)");page.pdf(path=str(root/'research'/f'ch{n}-reader-print.pdf'),format='A4',print_background=True);after_pdf=page.evaluate("[...document.querySelectorAll('details')].map(d=>d.open)");row['print']={'before':before,'during':during,'after':after,'after_pdf':after_pdf,'restored':before==after==after_pdf,'all_open_visible':all(d['open'] and d['visible'] for d in during)}
   page.close()
 b.close()
for n,row in reports.items():
 Path(f'book/research/ch{n}-reader-results.json').write_text(json.dumps(row,indent=2));print(n,json.dumps(row))
 assert all(v['docWidth']<=v['width'] and v['mathErrors']==0 and not v['brokenImages'] and not v['pageErrors'] and v['math']>0 for v in row['views'].values())
 assert row['print']['restored'] and row['print']['all_open_visible']

