from pathlib import Path
from playwright.sync_api import sync_playwright
import hashlib,json,fitz
b=Path.cwd()/'book';h=b/'chapters/ch65-s02.html';sha=hashlib.sha256(h.read_bytes()).hexdigest();out={'html_hash_start':sha,'views':[]}
with sync_playwright() as p:
 browser=p.chromium.launch()
 for w in (1440,390):
  page=browser.new_page(viewport={'width':w,'height':900});err=[];page.on('pageerror',lambda e:err.append(str(e)));page.on('requestfailed',lambda r:err.append(r.url));page.goto(h.as_uri(),wait_until='load');page.evaluate('MathJax.startup.promise');d=page.evaluate('''()=>({width:document.documentElement.scrollWidth,math:document.querySelectorAll('mjx-container').length,errors:[...document.querySelectorAll('mjx-merror,[data-mml-node=merror]')].map(x=>x.textContent),bad:[...document.images].filter(i=>!i.naturalWidth).length,anchors:[...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.getElementById(a.hash.slice(1))).map(a=>a.hash),plot:(()=>{let x=document.querySelector('.plot');x.scrollLeft=9999;return {width:x.clientWidth,scroll:x.scrollWidth,moved:x.scrollLeft}})()})''');d['pageerrors']=err;out['views'].append(d);page.evaluate("document.querySelector('.plot').scrollLeft=0");page.screenshot(path=str(b/f'research/ch65-s02-{w}.png'),full_page=True)
  if w==1440:
   page.evaluate("document.querySelectorAll('details').forEach((d,i)=>d.open=i%2===1)");before=page.locator('details').evaluate_all('(es)=>es.map(e=>e.open)');page.pdf(path=str(b/'research/ch65-s02-print.pdf'),prefer_css_page_size=True,print_background=True);after=page.locator('details').evaluate_all('(es)=>es.map(e=>e.open)');out['details_before']=before;out['details_after']=after
  page.close()
 browser.close()
pdf=fitz.open(b/'research/ch65-s02-print.pdf');txt=' '.join(' '.join(x.get_text() for x in pdf).split());out['print']={'pages':len(pdf),'word_counts':[len(x.get_text('words')) for x in pdf],'outside':[i+1 for i,x in enumerate(pdf) if any(w[0]<0 or w[1]<0 or w[2]>x.rect.width or w[3]>x.rect.height for w in x.get_text('words'))],'solutions':[f'Problem {i}' in txt for i in range(1,6)],'solution_body_passages':[q in txt for q in ('Symmetry and','cancellation and translation','Both','canceled by differentiating','exactly the massless result')],'pdf_sha256':hashlib.sha256((b/'research/ch65-s02-print.pdf').read_bytes()).hexdigest()};out['html_hash_end']=hashlib.sha256(h.read_bytes()).hexdigest();(b/'research/ch65-s02-reader.json').write_text(json.dumps(out,indent=2),encoding='utf8');print(json.dumps(out,indent=2))
