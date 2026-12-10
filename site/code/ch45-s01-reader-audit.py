from playwright.sync_api import sync_playwright
from pathlib import Path
import hashlib,json
root=Path('book').resolve();p=root/'chapters'/'ch45-s01.html';row={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'views':{}}
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe',headless=True)
 for w in (1440,390):
  pg=b.new_page(viewport={'width':w,'height':900});errors=[];pg.on('pageerror',lambda e:errors.append(str(e)));pg.goto(p.as_uri(),wait_until='load');pg.evaluate('MathJax.startup.promise');pg.evaluate("Promise.all([...document.images].map(i=>i.decode().catch(()=>null)))")
  info=pg.evaluate('''()=>({width:innerWidth,docWidth:document.documentElement.scrollWidth,math:document.querySelectorAll('mjx-container').length,mathErrors:document.querySelectorAll('mjx-merror').length,brokenImages:[...document.images].filter(x=>!x.complete||x.naturalWidth===0).map(x=>x.src)})''');info['pageErrors']=errors;row['views'][str(w)]=info;pg.screenshot(path=str(root/'research'/f'ch45-s01-reader-{w}.png'),full_page=True)
  if w==390:
   pg.emulate_media(media='print');pg.pdf(path=str(root/'research'/'ch45-s01-reader-print.pdf'),format='A4',print_background=True);row['print']={'details':pg.locator('details').count(),'note':'No collapsible solutions; all worked examples are inline.'}
  pg.close()
 b.close()
(root/'research'/'ch45-s01-reader-results.json').write_text(json.dumps(row,indent=2));print(json.dumps(row,indent=2));assert all(v['docWidth']<=v['width'] and v['mathErrors']==0 and not v['brokenImages'] and not v['pageErrors'] and v['math']>0 for v in row['views'].values())
