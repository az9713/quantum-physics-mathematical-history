from pathlib import Path
import re,json,hashlib,xml.etree.ElementTree as ET
import numpy as np
from playwright.sync_api import sync_playwright
b=Path(__file__).resolve().parents[1];out={'sha256':hashlib.sha256((b/'chapters/ch28.html').read_bytes()).hexdigest(),'svg':[],'browser':[]}
# Independently invert the documented physical plotting rectangle in SVG points.
for name,lim in [('dimer',(0,.5,0,1.04)),('magnon',(-3.3,3.3,-.1,5.1))]:
 tree=ET.parse(b/f'figures/ch28-{name}.svg');xmin,xmax,ymin,ymax=lim
 for gid in ['exact','quadratic']+(['charge'] if name=='dimer' else []):
  group=next(e for e in tree.iter() if e.get('id')==gid);path=group.find('.//{*}path').get('d')
  xy=np.array(re.findall(r'[ML]\s+([-\d.]+)\s+([-\d.]+)',path),float)
  x=xmin+(xy[:,0]-74.52)/(622.08-74.52)*(xmax-xmin)
  y=ymin+(296.352-xy[:,1])/(296.352-24.696)*(ymax-ymin)
  expected=(np.sqrt(1+16*x*x)-1)/2 if name=='dimer' and gid=='exact' else 4*x*x if name=='dimer' and gid=='quadratic' else (1-1/np.sqrt(1+16*x*x))/2 if name=='dimer' else 1-np.cos(x) if gid=='exact' else x*x/2
  err=float(max(abs(y-expected)));assert err<1e-7,(name,gid,err)
  out['svg'].append({'figure':name,'curve':gid,'points':len(x),'error':err})
 if name=='magnon':
  group=next(e for e in tree.iter() if e.get('id')=='ring')
  xy=np.array([[float(e.get('x')),float(e.get('y'))] for e in group.iter() if e.tag.endswith('use')])
  x=-3.3+(xy[:,0]-74.52)/(622.08-74.52)*6.6
  y=-.1+(296.352-xy[:,1])/(296.352-24.696)*5.2
  assert len(x)==16 and max(abs(y-(1-np.cos(x))))<3e-8
  assert max(abs(np.sort(x)-np.arange(-8,8)*np.pi/8))<1e-8
  out['svg'].append({'figure':name,'curve':'ring markers','points':16,'error':float(max(abs(y-(1-np.cos(x)))))})
with sync_playwright() as p:
 browser=p.chromium.launch(headless=True)
 for width in [1440,390]:
  page=browser.new_page(viewport={'width':width,'height':1050});page.goto((b/'chapters/ch28.html').as_uri());page.evaluate('async()=>{await MathJax.startup.promise;await document.fonts.ready}')
  r=page.evaluate('''()=>({width:innerWidth,scroll:document.documentElement.scrollWidth,math:document.querySelectorAll('mjx-container').length,errors:[...document.querySelectorAll('mjx-merror')].map(x=>x.textContent),failed:[...document.images].filter(x=>!x.complete||!x.naturalWidth).length})''')
  for anchor in ['fig-dimer','fig-magnon','historical']:
   page.locator('#'+anchor).scroll_into_view_if_needed();page.screenshot(path=str(b/f'reviews/ch28-review-{anchor}-{width}.png'))
  if width==390:
   page.locator('#fig-magnon').scroll_into_view_if_needed()
   r['figure_scroll']=page.locator('#fig-magnon').evaluate('''e=>{let a=e.querySelector('a');a.scrollLeft=a.scrollWidth;e.scrollLeft=e.scrollWidth;return {figure:e.scrollWidth,client:e.clientWidth,anchor:a.scrollWidth,anchorClient:a.clientWidth}}''')
   page.screenshot(path=str(b/'reviews/ch28-review-mobile-right.png'))
  r['solutions']=page.evaluate('''()=>{let d=[...document.querySelectorAll('details')];d[1].open=true;const old=d.map(x=>x.open);dispatchEvent(new Event('beforeprint'));let expanded=d.every(x=>x.open);dispatchEvent(new Event('afterprint'));return {count:d.length,expanded,restored:d.every((x,i)=>x.open===old[i])}}''')
  assert r['width']==r['scroll'] and not r['errors'] and not r['failed'];out['browser'].append(r)
  if width==1440:
   page.emulate_media(media='print');page.evaluate("dispatchEvent(new Event('beforeprint'))");page.pdf(path=str(b/'reviews/ch28-review-print.pdf'),format='A4',print_background=True)
 browser.close()
(b/'reviews/ch28-review-visual-results.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
