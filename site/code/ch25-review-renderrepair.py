from pathlib import Path
import hashlib,json
from playwright.sync_api import sync_playwright
B=Path(__file__).resolve().parents[1];P=B/'chapters/ch25.html';before=(B/'research/ch25-render-91bf7fa1-before.html').read_bytes();after=P.read_bytes();assert before.count(b'\\begin{psmallmatrix}')==2 and before.count(b'\\end{psmallmatrix}')==2;assert before.replace(b'\\begin{psmallmatrix}',b'\\begin{pmatrix}').replace(b'\\end{psmallmatrix}',b'\\end{pmatrix}')==after
out={'before_sha256':hashlib.sha256(before).hexdigest(),'after_sha256':hashlib.sha256(after).hexdigest(),'only_four_environment_names_changed':True,'viewports':[]}
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe',headless=True);page=b.new_page();page.goto(P.as_uri());page.evaluate('MathJax.startup.promise.then(()=>undefined)')
 # Both native CHTML error wrappers and SVG MathML error/error-color variants.
 check='''()=>({math:document.querySelectorAll('mjx-container').length,merror:document.querySelectorAll('mjx-merror,[data-mml-node="merror"],merror').length,red:[...document.querySelectorAll('mjx-container *')].filter(e=>/^(red|#f00|#ff0000)$/i.test(e.getAttribute('fill')||'')||/^(red|#f00|#ff0000)$/i.test(e.getAttribute('stroke')||'')).length,overflow:document.documentElement.scrollWidth>innerWidth+1})'''
 for width in [1440,390]:
  page.set_viewport_size({'width':width,'height':1000});state=page.evaluate(check);state['width']=width;assert not state['merror'] and not state['red'] and not state['overflow'];out['viewports'].append(state)
  targets=[page.locator('.proof').filter(has_text='Decompose').first,page.locator('#problem-relax')]
  for i,t in enumerate(targets,1):t.screenshot(path=str(B/f'reviews/ch25-review-matrix-{i}-{width}.png'))
 page.locator('details').evaluate_all('ds=>ds.forEach((d,i)=>d.open=i%2===0)');saved=page.locator('details').evaluate_all('ds=>ds.map(d=>d.open)');page.evaluate("dispatchEvent(new Event('beforeprint'))");page.emulate_media(media='print');page.set_viewport_size({'width':794,'height':1123});out['print']=page.evaluate(check);assert not out['print']['merror'] and not out['print']['red'];out['print']['solutions_open']=page.locator('details').evaluate_all('ds=>ds.every(d=>d.open)');assert out['print']['solutions_open'];page.pdf(path=str(B/'reviews/ch25-review-renderrepair-print.pdf'),format='A4',print_background=True);page.emulate_media(media='screen');page.evaluate("dispatchEvent(new Event('afterprint'))");out['print']['restored']=saved==page.locator('details').evaluate_all('ds=>ds.map(d=>d.open)');assert out['print']['restored'];b.close()
(B/'reviews/ch25-review-renderrepair-results.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
