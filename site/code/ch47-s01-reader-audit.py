from playwright.sync_api import sync_playwright
from pathlib import Path
import hashlib,json
root=Path('book').resolve();p=root/'chapters'/'ch47-s01.html';row={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'views':{}}
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe',headless=True)
 for w in (1440,390):
  pg=b.new_page(viewport={'width':w,'height':900});errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(p.as_uri(),wait_until='load');pg.evaluate('MathJax.startup.promise');pg.evaluate("Promise.all([...document.images].map(i=>{i.loading='eager';return i.decode().catch(()=>null)}))")
  info=pg.evaluate('''()=>({width:innerWidth,docWidth:document.documentElement.scrollWidth,math:document.querySelectorAll('mjx-container').length,mathErrors:document.querySelectorAll('mjx-merror').length,brokenImages:[...document.images].filter(x=>!x.complete||x.naturalWidth===0).map(x=>x.src),details:document.querySelectorAll('details').length})''');info['pageErrors']=errors;row['views'][str(w)]=info;pg.screenshot(path=str(root/'research'/f'ch47-s01-reader-{w}.png'),full_page=True)
  if w==390:
   before=pg.evaluate('''()=>[...document.querySelectorAll('details')].map((d,i)=>(d.open=i%2===0,d.open))''');pg.emulate_media(media='print');pg.evaluate("window.dispatchEvent(new Event('beforeprint'))");during=pg.evaluate("[...document.querySelectorAll('details')].map(d=>({open:d.open,visible:!!d.querySelector('p').getClientRects().length}))");pg.evaluate("window.dispatchEvent(new Event('afterprint'))");after=pg.evaluate("[...document.querySelectorAll('details')].map(d=>d.open)");pg.pdf(path=str(root/'research'/'ch47-s01-reader-print.pdf'),format='A4',print_background=True);after_pdf=pg.evaluate("[...document.querySelectorAll('details')].map(d=>d.open)");row['print']={'before':before,'during':during,'after':after,'after_pdf':after_pdf,'restored':before==after==after_pdf,'all_open_visible':all(d['open'] and d['visible'] for d in during)}
  pg.close()
 b.close()
(root/'research'/'ch47-s01-reader-results.json').write_text(json.dumps(row,indent=2));print(json.dumps(row,indent=2));assert all(v['docWidth']<=v['width'] and v['mathErrors']==0 and not v['brokenImages'] and not v['pageErrors'] and v['math']>0 for v in row['views'].values());assert row['print']['restored'] and row['print']['all_open_visible']
