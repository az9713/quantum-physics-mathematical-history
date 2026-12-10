from pathlib import Path
import hashlib,json
from playwright.sync_api import sync_playwright
root=Path(r'workspace'); out=root/'book'/'reviews'; src=root/'book'/'chapters'/'ch54-s02.html'
errors=[]; failed=[]; bad=[]; results={}
with sync_playwright() as p:
 b=p.chromium.launch(headless=True)
 for label,width,height in [('desktop',1440,960),('mobile',390,844)]:
  page=b.new_page(viewport={'width':width,'height':height},device_scale_factor=1)
  page.on('console',lambda m:errors.append(m.text) if m.type=='error' else None)
  page.on('pageerror',lambda e:errors.append(str(e)))
  page.on('requestfailed',lambda r:failed.append({'url':r.url,'failure':r.failure}))
  page.on('response',lambda r:bad.append({'url':r.url,'status':r.status}) if r.status>=400 else None)
  resp=page.goto(src.as_uri(),wait_until='load'); page.evaluate('''async()=>{if(window.MathJax?.startup?.promise) await MathJax.startup.promise}''')
  page.wait_for_timeout(250)
  results[label]={'status':resp.status if resp else None,**page.evaluate('''()=>({viewport:innerWidth,docWidth:document.documentElement.scrollWidth,bodyWidth:document.body.scrollWidth,mathContainers:document.querySelectorAll('mjx-container').length,mathErrors:[...document.querySelectorAll('mjx-merror')].map(x=>x.textContent),anchors:[...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.getElementById(decodeURIComponent(a.hash.slice(1)))).map(a=>a.hash),missingImages:[...document.images].filter(i=>!i.complete||!i.naturalWidth).length,svg:{width:document.querySelector('figure svg')?.getBoundingClientRect().width,scroll:document.querySelector('figure')?.scrollWidth,client:document.querySelector('figure')?.clientWidth}})''')}
  page.screenshot(path=str(out/f'ch54-s02-helium3-luna-{label}.png'),full_page=True)
  if label=='desktop':
   page.emulate_media(media='print'); page.pdf(path=str(out/'ch54-s02-helium3-luna-print.pdf'),format='A4',print_background=True)
  page.close()
 b.close()
res={'html_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'pages':results,'console_errors':errors,'failed_requests':failed,'bad_responses':bad,'screenshots':['ch54-s02-helium3-luna-desktop.png','ch54-s02-helium3-luna-mobile.png'],'pdf':'ch54-s02-helium3-luna-print.pdf'}
(out/'ch54-s02-helium3-luna-browser.json').write_text(json.dumps(res,indent=2)+'\n',encoding='utf-8'); print(json.dumps(res,indent=2))
