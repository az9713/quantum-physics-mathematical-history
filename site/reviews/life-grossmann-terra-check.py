from pathlib import Path
from hashlib import sha256
from urllib.parse import unquote,urlsplit
from bs4 import BeautifulSoup
from playwright.sync_api import sync_playwright
import json
root=Path.cwd(); f=root/'book/lives/grossmann.html'; before=sha256(f.read_bytes()).hexdigest(); soup=BeautifulSoup(f.read_text(encoding='utf8'),'html.parser'); bad=[]
for node in soup.select('[href],[src]'):
 for k in ('href','src'):
  v=node.get(k)
  if not v:continue
  u=urlsplit(v)
  if u.scheme or u.netloc:continue
  q=(f.parent/unquote(u.path)).resolve() if u.path else f.resolve()
  if not q.exists():bad.append(v)
out={'hash':before,'missing_local':bad,'views':[]}
with sync_playwright() as p:
 b=p.chromium.launch(); page=b.new_page(); errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 for w in (1440,390):
  page.set_viewport_size({'width':w,'height':900}); page.goto(f.as_uri(),wait_until='networkidle'); page.screenshot(path=str(root/f'book/reviews/life-grossmann-terra-{w}.png'))
  out['views'].append(page.evaluate('''()=>({width:innerWidth,scroll:document.documentElement.scrollWidth,images:[...document.images].map(x=>({natural:x.naturalWidth,width:x.getBoundingClientRect().width,min:getComputedStyle(x).minWidth})),fragments:[...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.getElementById(decodeURIComponent(a.hash.slice(1)))).map(a=>a.hash)})'''))
 page.emulate_media(media='print');page.pdf(path=str(root/'book/reviews/life-grossmann-terra-print.pdf'),format='Letter',print_background=True);b.close()
out['errors']=errors;out['after']=sha256(f.read_bytes()).hexdigest();(root/'book/reviews/life-grossmann-terra-check.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
