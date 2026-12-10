from pathlib import Path
from hashlib import sha256
from playwright.sync_api import sync_playwright
import json
root=Path.cwd(); f=root/'book/lives/minkowski.html'; before=sha256(f.read_bytes()).hexdigest(); out={'hash':before,'views':[]}
with sync_playwright() as p:
 b=p.chromium.launch(); page=b.new_page(); errors=[]; page.on('pageerror',lambda e:errors.append(str(e)))
 for w in (1440,390):
  page.set_viewport_size({'width':w,'height':900}); page.goto(f.as_uri(),wait_until='networkidle'); page.screenshot(path=str(root/f'book/reviews/life-minkowski-terra-{w}.png'))
  out['views'].append(page.evaluate('''()=>({width:innerWidth,scroll:document.documentElement.scrollWidth,image:(()=>{let x=document.querySelector('.portrait img'),r=x.getBoundingClientRect();return {width:r.width,natural:x.naturalWidth,min:getComputedStyle(x).minWidth}})(),missing:[...document.images].filter(x=>!x.complete||!x.naturalWidth).length,fragments:[...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.getElementById(decodeURIComponent(a.hash.slice(1)))).map(a=>a.hash)})'''))
 page.emulate_media(media='print'); page.pdf(path=str(root/'book/reviews/life-minkowski-terra-print.pdf'),format='Letter',print_background=True); b.close()
out['errors']=errors; out['after']=sha256(f.read_bytes()).hexdigest(); print(json.dumps(out,indent=2)); (root/'book/reviews/life-minkowski-terra-check.json').write_text(json.dumps(out,indent=2))
