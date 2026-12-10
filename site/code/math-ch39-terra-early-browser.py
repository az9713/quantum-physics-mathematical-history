from pathlib import Path
from playwright.sync_api import sync_playwright
import json,hashlib
root=Path(__file__).resolve().parents[1]; out=[]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe',headless=True)
 for ch in ('39','40'):
  f=root/'chapters'/('ch'+ch+'.html'); h=hashlib.sha256(f.read_bytes()).hexdigest()
  for width in (1440,390):
   page=b.new_page(viewport={'width':width,'height':900},device_scale_factor=1); errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
   page.goto(f.as_uri(),wait_until='load');page.evaluate('MathJax.startup.promise');page.wait_for_timeout(400)
   info=page.evaluate('''() => ({overflow:document.documentElement.scrollWidth-innerWidth, images:[...document.images].filter(x=>!x.complete||!x.naturalWidth).map(x=>x.src), matherrors:[...document.querySelectorAll('mjx-merror')].map(e=>e.textContent.slice(0,120)), formulas:document.querySelectorAll('mjx-container').length, rawmath:[...document.querySelectorAll('main p')].filter(e=>e.textContent.includes('\\\\(')).length, detailCount:document.querySelectorAll('details').length})''')
   page.screenshot(path=str(root/'research'/('math-ch'+ch+'-terra-early-'+str(width)+'.png')),full_page=False)
   info.update({'chapter':ch,'width':width,'sha256':h,'pageerrors':errors});out.append(info);page.close()
 b.close()
print(json.dumps(out,indent=2))
