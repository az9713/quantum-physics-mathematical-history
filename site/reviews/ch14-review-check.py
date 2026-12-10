from pathlib import Path
import json,hashlib,re,math,platform,xml.etree.ElementTree as ET
import numpy as np
from scipy.integrate import quad
from scipy.special import erf
root=Path('book'); out={}; checks=[]
def check(name,error,tol):
 checks.append({'name':name,'error':float(error),'tolerance':tol}); assert error<tol,(name,error)
A=(2/np.pi)**.25
def amp(x):
 return A/(2*np.sqrt(2))*np.exp(-x*x/4+1.2j*x)*(erf(.8-.5j*x)-erf(-3.2-.5j*x))
weight=quad(lambda k:math.sqrt(2/math.pi)*math.exp(-2*(k-1.2)**2),-2,2,epsabs=1e-13)[0]
shown=quad(lambda x:abs(amp(x))**2,-12,12,epsabs=1e-12,limit=300)[0]
author=json.loads((root/'code/ch14-results.json').read_text())
check('band probability',abs(weight-author['figures'][1]['band_weight_exact']),1e-13)
check('position window via complex erf and adaptive integral',abs(shown-author['figures'][1]['projected_weight_in_displayed_window']),2e-11)
for rec in author['figures'][3]['partial_sums']:
 n=rec['N']; val=2*1.8/(2*np.pi)
 for k in range(1,n+1):
  # Pair +/- terms via cosine integral, avoiding the author complex coefficient implementation.
  val+=4/(np.pi*k*k)*math.sin(k)*math.sin(.9*k)*math.cos(.8*k)
 check('cross Parseval N='+str(n),abs(val-rec['sum_real']),1e-12)
# Validate every saved SVG data-path vertex against analytic curves, inverting its clipping-rectangle map.
ns={'s':'http://www.w3.org/2000/svg'}
svg_records=[]
for stem in ['phase-boundary','energy-band','partial-trace','integrated-normalization']:
 tree=ET.parse(root/'figures'/('ch14-'+stem+'.svg')); doc=tree.getroot()
 clips={c.attrib['id']:list(c)[0].attrib for c in doc.findall('.//s:clipPath',ns)}
 axes=doc.findall('.//s:g',ns)
 panel=0
 for ax in axes:
  if not re.fullmatch(r'axes_\d+',ax.get('id','')):continue
  panel+=1
  for group in ax.findall('s:g',ns):
   if not group.get('id','').startswith('line2d_'):continue
   for path in group.findall('s:path',ns):
    style=path.get('style',''); color=next((c for c in ['#73c5f4','#e8b86b','#d395e8'] if c in style),None)
    clip=path.get('clip-path','')
    if not color or not clip:continue
    dat=path.get('d',''); nums=np.array([float(s) for s in re.findall(r'[-+]?(?:\d*\.\d+|\d+)(?:e[-+]?\d+)?',dat)]).reshape(-1,2)
    rect=clips[clip[5:-1]]; left,top,w,h=[float(rect[q]) for q in ['x','y','width','height']]
    px,py=nums.T
    if stem=='phase-boundary':
     x=(px-left)/w
     if panel==1:y=2.15-(py-top)/h*3.3; expected=x+{'#d395e8':-1,'#73c5f4':0,'#e8b86b':1}[color]
     else:y=1.05-(py-top)/h*1.08;expected=np.minimum(x*x,(x-1)**2) if color=='#e8b86b' else (x+(-1 if color=='#d395e8' else 0))**2
    elif stem=='partial-trace':
     x=(px-left)/w*np.pi/4;y=1.06-(py-top)/h*1.1
     expected=(np.cos(x)**2 if color=='#73c5f4' else np.sin(x)**2) if panel==1 else ((1-.5*np.sin(2*x)**2 if color=='#73c5f4' else np.ones_like(x)) if panel==2 else (np.sin(2*x) if color=='#73c5f4' else np.zeros_like(x)))
    elif stem=='energy-band':
     if panel==1:
      x=-3.5+(px-left)/w*8; peak=math.sqrt(2/math.pi); y=peak*1.05-(py-top)/h*peak*1.1
      if color=='#e8b86b':
       check('SVG band boundaries',np.max(np.abs(np.abs(x)-2)),3e-6);continue
      expected=np.sqrt(2/np.pi)*np.exp(-2*(x-1.2)**2)
     elif panel==2:
      x=-12+(px-left)/w*24;peak=1/np.sqrt(2*np.pi);y=peak*1.05-(py-top)/h*peak*1.1
      expected=np.exp(-x*x/2)/np.sqrt(2*np.pi) if color=='#73c5f4' else abs(amp(x))**2
     else:
      x=(px-left)/w*9;y=1.03-(py-top)/h*1.03
      if color=='#e8b86b':
       check('SVG band energy cutoff',np.max(abs(x-4)),3e-6);continue
      expected=.5*(erf(np.sqrt(2)*(np.sqrt(np.maximum(x,0))-1.2))+erf(np.sqrt(2)*(np.sqrt(np.maximum(x,0))+1.2)))
    elif stem=='integrated-normalization':
     if panel==1:
      x=-np.pi+(px-left)/w*2*np.pi;y=1.6-(py-top)/h*2.2
      expected=np.ones_like(x) if color=='#73c5f4' else np.zeros_like(x)
      check('SVG interval endpoints '+color,np.max(abs(x-([-0.7,1.3] if color=='#73c5f4' else [.2,2.]))),3e-6)
     else:
      lo,hi=np.log10([4,4096]);gap=(hi-lo)*.05;x=10**(lo-gap+(px-left)/w*(hi-lo+2*gap))
      lows=min(r['error'] for r in author['figures'][3]['partial_sums']);highs=4/(np.pi*4)
      ly,hy=np.log10([lows,highs]);gap=(hy-ly)*.05;y=10**(hy+gap-(py-top)/h*(hy-ly+2*gap))
      expected=4/(np.pi*x) if color=='#e8b86b' else np.array([author['figures'][3]['partial_sums'][int(round(np.log2(z)))-2]['error'] for z in x])
    else:continue
    err=float(np.max(abs(y-expected)));check(f'SVG {stem} panel {panel} {color}',err,3e-6)
    svg_records.append({'figure':stem,'panel':panel,'color':color,'vertices':len(nums),'max_error':err})
out={'reviewer':'independent mathematical review','python':platform.python_version(),'manuscript_sha256':hashlib.sha256((root/'chapters/ch14.html').read_bytes()).hexdigest(),'band_weight':weight,'window_weight':shown,'checks':checks,'svg_vertex_checks':svg_records,'limits':'All four SVG main colored line paths checked by inverse plot-coordinate mapping; fill polygon/marker shapes inspected visually. Numerical agreement supplements analytic review.'}
(root/'reviews/ch14-review-results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
