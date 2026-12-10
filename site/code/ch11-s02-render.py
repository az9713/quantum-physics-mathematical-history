from pathlib import Path
from playwright.sync_api import sync_playwright
import json,hashlib
p=Path('book/chapters/ch11-s02.html').resolve(); result={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'viewports':[]}; errors=[]
with sync_playwright() as x:
 b=x.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe',headless=True); page=b.new_page();page.on('pageerror',lambda e:errors.append(str(e)));page.goto(p.as_uri());page.evaluate('MathJax.startup.promise.then(()=>undefined)')
 for w in [1440,390]:
  page.set_viewport_size({'width':w,'height':900});d=page.evaluate('''()=>({width:innerWidth,math:document.querySelectorAll('mjx-container').length,matherrors:document.querySelectorAll('mjx-merror').length,overflow:document.documentElement.scrollWidth>innerWidth+1,images:[...document.images].every(i=>i.complete&&i.naturalWidth>0)})''');result['viewports'].append(d);page.screenshot(path=f'book/research/ch11-s02-screen-{w}.png',full_page=False)
 page.locator('details').evaluate_all('ds=>ds.forEach((d,i)=>d.open=(i%2===0))');before=page.locator('details').evaluate_all('ds=>ds.map(d=>d.open)');page.evaluate("dispatchEvent(new Event('beforeprint'))");result['print_open']=page.locator('details').evaluate_all('ds=>ds.every(d=>d.open)');page.emulate_media(media='print');page.pdf(path='book/research/ch11-s02-print.pdf',format='A4',print_background=True);page.emulate_media(media='screen');page.evaluate("dispatchEvent(new Event('afterprint'))");result['print_restored']=before==page.locator('details').evaluate_all('ds=>ds.map(d=>d.open)');b.close()
result['page_errors']=errors;Path('book/research/ch11-s02-render-results.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
