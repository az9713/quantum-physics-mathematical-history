from pathlib import Path
from playwright.sync_api import sync_playwright
import json,hashlib
root=Path('book').resolve();out={}
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe',headless=True)
 for name in ('gell_mann','zweig'):
  f=root/'lives'/f'{name}.html';r={'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'views':{}}
  for w in (1440,390):
   pg=b.new_page(viewport={'width':w,'height':900});err=[];pg.on('pageerror',lambda x:err.append(str(x)));pg.goto(f.as_uri(),wait_until='load');pg.evaluate("Promise.all([...document.images].map(i=>i.decode().catch(()=>null)))")
   info=pg.evaluate("() => ({width:innerWidth,docWidth:document.documentElement.scrollWidth,brokenImages:[...document.images].filter(i=>!i.complete||!i.naturalWidth).map(i=>i.src)})");info['pageErrors']=err;r['views'][str(w)]=info;pg.screenshot(path=str(root/'research'/f'life-{name}-reader-{w}.png'),full_page=True)
   if w==390:pg.emulate_media(media='print');pg.pdf(path=str(root/'research'/f'life-{name}-print.pdf'),format='A4',print_background=True)
   pg.close()
  out[name]=r
 b.close()
(root/'research'/'life-gell_mann-zweig-reader-results.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
assert all(v['width']>=v['docWidth'] and not v['brokenImages'] and not v['pageErrors'] for x in out.values() for v in x['views'].values())
