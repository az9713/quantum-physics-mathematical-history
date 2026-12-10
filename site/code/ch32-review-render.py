from pathlib import Path
import json,hashlib,re
from playwright.sync_api import sync_playwright
B=Path(__file__).resolve().parents[1];P=B/'chapters/ch32.html';out={'sha256':hashlib.sha256(P.read_bytes()).hexdigest(),'viewports':[]}
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe',headless=True);page=b.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto(P.as_uri());page.evaluate('MathJax.startup.promise.then(()=>undefined)')
 for width in [1440,390]:
  page.set_viewport_size({'width':width,'height':1000})
  state=page.evaluate('''()=>({width:innerWidth,math:document.querySelectorAll('mjx-container').length,errors:document.querySelectorAll('mjx-merror').length,overflow:document.documentElement.scrollWidth>innerWidth+1,images:[...document.images].every(i=>i.complete&&i.naturalWidth),solutions:document.querySelectorAll('details').length})''');assert not state['errors'] and not state['overflow'] and state['images'];out['viewports'].append(state)
  page.evaluate('scrollTo(0,0)');page.screenshot(path=str(B/f'reviews/ch32-review-opening-{width}.png'))
  for i,fig in enumerate(page.locator('figure').all(),1):
   fig.screenshot(path=str(B/f'reviews/ch32-review-figure-{i}-{width}.png'))
   if width==390:
    fig.locator('.table-scroll').evaluate('e=>e.scrollLeft=e.scrollWidth');fig.screenshot(path=str(B/f'reviews/ch32-review-figure-{i}-390-right.png'));fig.locator('.table-scroll').evaluate('e=>e.scrollLeft=0')
 page.locator('details').evaluate_all('ds=>ds.forEach((d,i)=>d.open=i%3===0)');saved=page.locator('details').evaluate_all('ds=>ds.map(d=>d.open)');page.evaluate("dispatchEvent(new Event('beforeprint'))");page.emulate_media(media='print');page.set_viewport_size({'width':794,'height':1123})
 out['print']=page.evaluate('''()=>({opened:[...document.querySelectorAll('details')].every(d=>d.open),visible:[...document.querySelectorAll('.solution')].every(d=>getComputedStyle(d).display!=='none'&&d.getBoundingClientRect().height>0),displaysFit:[...document.querySelectorAll('mjx-container[display="true"] > svg')].every(s=>s.getBoundingClientRect().width<=s.parentElement.clientWidth+1)})''');assert all(out['print'].values());page.pdf(path=str(B/'reviews/ch32-review-print.pdf'),format='A4',print_background=True);page.emulate_media(media='screen');page.evaluate("dispatchEvent(new Event('afterprint'))");out['print']['restored']=saved==page.locator('details').evaluate_all('ds=>ds.map(d=>d.open)');assert out['print']['restored'];out['page_errors']=errors;assert not errors;b.close()
(B/'reviews/ch32-review-render-results.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
