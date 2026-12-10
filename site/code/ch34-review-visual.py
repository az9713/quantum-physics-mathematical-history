from pathlib import Path
import json,re,math,itertools,hashlib,xml.etree.ElementTree as ET
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import logsumexp
from playwright.sync_api import sync_playwright
B=Path(__file__).resolve().parents[1]
out={'sha256':hashlib.sha256((B/'chapters/ch34.html').read_bytes()).hexdigest(),'curves':[]}
def xy(group,ylow,yhigh):
 p=group.find('.//{*}path');a=np.array(re.findall(r'[ML]\s+([-\d.]+)\s+([-\d.]+)',p.get('d')),float)
 a[:,0]=(a[:,0]-84.3696)/(647.5032-84.3696)*5
 a[:,1]=ylow+(314.496-a[:,1])/(314.496-18.72)*(yhigh-ylow)
 return a
def entropy(b):
 if b<=1:return math.log(2)-b*b/4
 def delta(q):
  y=b*math.sqrt(q)
  return quad(lambda x:math.cosh(x)**-2*math.exp(-x*x/(2*y*y)),0,25,epsabs=2e-12)[0]*2/(math.sqrt(2*math.pi)*y)
 q=brentq(lambda q:1-delta(q)-q,1e-9,1,xtol=2e-14);y=b*math.sqrt(q)
 return quad(lambda x:(math.log1p(math.exp(-2*x))+2*x/(math.exp(2*x)+1))*math.exp(-x*x/(2*y*y)),0,25,epsabs=2e-12)[0]*2/(math.sqrt(2*math.pi)*y)-b*b*(1-q)**2/4
for name in ['path','entropy']:
 tree=ET.parse(B/f'figures/ch34-{name}.svg')
 gids=[f'path-{n}' for n in [8,32,128,512]] if name=='path' else ['high','trial']
 for gid in gids:
  g=next(e for e in tree.iter() if e.get('id')==gid);a=xy(g,*((-.025,1.025) if name=='path' else (-.21,.74)))
  if name=='path':
   n=int(gid.split('-')[1]);distance=abs(np.arange(n)[:,None]-np.arange(n)[None,:]);expected=np.array([np.mean(np.tanh(b)**(2*distance)) for b in a[:,0]])
  else:expected=np.array([entropy(b) for b in a[:,0]])
  err=float(max(abs(expected-a[:,1])));assert err<8e-8,(gid,err)
  out['curves'].append({'id':gid,'points':len(a),'maxerror':err})
# Independently enumerate all states using integer bit words, same disclosed
# sample seed, to check both marker means and standard errors.
spins=2*((np.arange(256)[:,None]>>np.arange(8))&1)-1
G=np.random.default_rng(341975).standard_normal((1024,28));X=np.zeros((1024,256))
for k,(i,j) in enumerate(itertools.combinations(range(8),2)):X+=G[:,k,None]*(spins[:,i]*spins[:,j])[None,:]/math.sqrt(8)
stats=[]
for b in np.arange(21)/4:
 lp=b*X-logsumexp(b*X,axis=1)[:,None];h=-np.sum(np.exp(lp)*lp,axis=1)/8
 stats.append([b,float(h.mean()),float(np.std(h,ddof=1)/32)])
author=json.loads((B/'research/ch34-results.json').read_text())['markers']['values']
err=float(np.max(np.abs(np.array(stats)-np.array(author))));assert err<2e-14
out['independent_marker_stat_error']=err;out['markers']=stats
tree=ET.parse(B/'figures/ch34-entropy.svg');targets=[np.array(stats)[:,1]+sgn*np.array(stats)[:,2] for sgn in [-1,0,1]];marker_errors=[]
for group in tree.iter():
 if not group.get('id','').startswith('line2d'):continue
 uses=list(group.iter('{http://www.w3.org/2000/svg}use'))
 if len(uses)!=21:continue
 a=np.array([[float(e.get('x')),float(e.get('y'))] for e in uses]);x=(a[:,0]-84.3696)/(647.5032-84.3696)*5;y=-.21+(314.496-a[:,1])/(314.496-18.72)*.95
 assert max(abs(x-np.array(stats)[:,0]))<1e-8
 error=min(float(max(abs(y-target))) for target in targets);assert error<5e-9;marker_errors.append(error)
assert len(marker_errors)==3;out['svg_marker_and_caps_errors']=marker_errors
with sync_playwright() as p:
 br=p.chromium.launch();out['browser']=[]
 for width in [1440,390]:
  page=br.new_page(viewport={'width':width,'height':1050});page.goto((B/'chapters/ch34.html').as_uri());page.evaluate('async()=>{await MathJax.startup.promise;await document.fonts.ready}')
  result=page.evaluate('''()=>({width:innerWidth,scroll:document.documentElement.scrollWidth,math:document.querySelectorAll('mjx-container').length,errors:[...document.querySelectorAll('mjx-merror')].map(x=>x.textContent),failed:[...document.images].filter(x=>!x.complete||!x.naturalWidth).length})''')
  assert result['width']==result['scroll'] and not result['errors'] and not result['failed']
  for anchor in ['fig-path','fig-entropy','rsb']:
   page.locator('#'+anchor).scroll_into_view_if_needed();page.screenshot(path=str(B/f'reviews/ch34-review-{anchor}-{width}.png'))
  result['solutions']=page.evaluate('''()=>{let d=[...document.querySelectorAll('details')];d[1].open=true;let old=d.map(x=>x.open);dispatchEvent(new Event('beforeprint'));let expanded=d.every(x=>x.open);dispatchEvent(new Event('afterprint'));return {count:d.length,expanded,restored:d.every((x,i)=>x.open===old[i])}}''');out['browser'].append(result)
  if width==1440:
   page.emulate_media(media='print');page.evaluate("dispatchEvent(new Event('beforeprint'))");page.pdf(path=str(B/'reviews/ch34-review-print.pdf'),format='A4',print_background=True)
 br.close()
(B/'reviews/ch34-review-visual-results.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
