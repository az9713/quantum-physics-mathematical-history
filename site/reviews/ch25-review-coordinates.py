exec(open('book/reviews/ch25-review-check.py').read().split("# Inspect literal")[0])
import xml.etree.ElementTree as ET,re
ns={'s':'http://www.w3.org/2000/svg'}
num=lambda d:np.array([float(x) for x in re.findall(r'[-+]?(?:\d*\.\d+|\d+)(?:[eE][-+]?\d+)?',d)]).reshape(-1,2)
for name in ['diatomic','capacity','trap']:
 tree=ET.parse('book/figures/ch25-'+name+'.svg');t=tree.getroot()
 def ticks(axis):
  z=[]
  for g in t.findall('.//s:g',ns):
   if g.get('id','').startswith(axis+'tick_'):
    path=g.find('.//s:path',ns);txt=g.find('.//s:text',ns)
    if txt is not None:
     label=''.join(txt.itertext()).strip().replace('−','-')
     try:v=float(label)
     except:continue
     z.append((num(path.get('d'))[0,0 if axis=='x' else 1],v))
  return np.array(z)
 yt=ticks('y'); ym,yc=np.polyfit(yt[:,0],yt[:,1],1)
 xt=ticks('x')
 if name!='capacity':xm,xc=np.polyfit(xt[:,0],xt[:,1],1)
 else:
  # Major log ticks at .1,1,10: use actual first three major grid coordinates.
  pos=[]
  for k in range(1,4):
   g=t.find('.//s:g[@id="xtick_'+str(k)+'"]',ns);pos.append(num(g.find('.//s:path',ns).get('d'))[0,0])
  xm,xc=np.polyfit(pos,[-1,0,1],1)
 curves=[]
 for g in t.findall('.//s:g',ns):
  if g.get('id','').startswith('line2d'):
   for p in g.findall('s:path',ns):
    if 'clip-path' in p.attrib and len(p.get('d',''))>300:curves.append(num(p.get('d')))
 for j,xy in enumerate(curves):
  xx=xm*xy[:,0]+xc;yy=ym*xy[:,1]+yc
  if name=='diatomic':pred=np.sqrt(1.25+(-1 if j==0 else 1)*np.sqrt(1.5625-np.sin(np.pi*xx/2)**2))
  elif name=='capacity':pred=np.array([cap(10**x) for x in xx])
  else:pred=np.array([I(x) for x in xx])
  err=float(np.max(np.abs(yy-pred)));out[name+'_svg_data_max_error_'+str(j)]=err
  assert err<3e-6,(name,j,err)
import platform,hashlib,json
from pathlib import Path
out['environment']={'python':platform.python_version(),'numpy':np.__version__,'scipy':scipy.__version__}
out['manuscript_sha256']=hashlib.sha256(Path('book/chapters/ch25.html').read_bytes()).hexdigest()
Path('book/reviews/ch25-review-coordinate-results.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
