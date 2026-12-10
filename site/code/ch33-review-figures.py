"""Independent C33 data verification. Do not import any author functions."""
from pathlib import Path
from scipy.linalg import eigh_tridiagonal,solve_banded
from scipy.sparse.linalg import expm_multiply
from scipy.sparse import diags
from scipy.special import logsumexp
import numpy as np,json,hashlib,sys
from xml.etree import ElementTree as ET
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parents[1]; d=r/'research'; f=r/'figures'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
p=d/'ch33-check-results.json';R={'html':sha(r/'chapters/ch33.html'),'data':sha(p)}
F=json.loads(p.read_text('utf8'))['figures']
def verify(k,u,v,tol=1e-10):
 e=np.max(np.abs(np.asarray(u)-np.asarray(v)))
 R[k]=max(float(e),R.get(k,0)); assert e<tol,(k,e)
A=F['profiles']['data'];v=np.array(A['onsite']);n=len(v)
for name,V in [('clean',v*0),('random',v)]:
 E,P=eigh_tridiagonal(V,-np.ones(n-1),lapack_driver='stebz')
 j=79 if name=='clean' else np.argmin(abs(E))
 verify(name+' E',A[name+'_energy'],E[j])
 verify(name+' probability',A[name+'_probability'],P[:,j]**2)
 verify(name+' IPR',A[name+'_IPR'],sum(P[:,j]**4))
 mask=P[:,j]**2>1e-30
 R[name+' log display disagreement']=float(np.max(abs(np.log10(np.maximum(P[:,j]**2,1e-30))-np.log10(np.maximum(A[name+'_probability'],1e-30)))))
A=F['spreading']['data'];v=np.array(A['disorder']);n=len(v);x=np.arange(n)-n//2
for name,V in [('clean',v*0),('disorder',v)]:
 H=diags([-np.ones(n-1),V,-np.ones(n-1)],[-1,0,1]); W=expm_multiply(-1j*H,(x==0).astype(complex),start=0,stop=45,num=91)
 verify(name+' MSD',abs(W)**2@(x*x),A[name+'_MSD'],1e-8)
A=F['transmission']['data'];rng=np.random.default_rng(3302)
for l in [1,8]:
 D=A['results'][str(l)];V=rng.uniform(-l,l,(500,120))
 Y=[]
 for n in A['lengths']:
  # determinant recurrence for outgoing open-chain inverse, both contacts if n=1
  q=np.ones(500);p0=np.zeros(500)
  for j in range(n):
   q,p0=(V[:,j]-1j*((j==0)+(j==n-1)))*q-p0,q
  Y.append(np.log(4)-2*np.log(abs(q)))
 Y=np.array(Y).T
 verify('all raw log transmissions',Y,D['raw_log_T'],1e-8)
 verify('log averages',Y.mean(0),D['mean_log_T'])
 verify('transmission SE',Y.std(0,ddof=1)/np.sqrt(500),D['SE_log_T'])
 verify('average then log',logsumexp(Y,axis=0)-np.log(500),D['log_mean_T'])
A=F['fractional']['data'];rng=np.random.default_rng(3303);n=61
AB=-np.ones((3,n),complex);b=np.eye(n)[30];Y=[]
for v in rng.uniform(-8,8,(1500,n)):
 AB[1]=v-.15j
 Y.append(np.sqrt(abs(solve_banded((1,1),AB,b)[30:])))
Y=np.array(Y)
verify('fractional means',Y.mean(0),A['mean'])
verify('fractional SE',Y.std(0,ddof=1)/np.sqrt(len(Y)),A['SE'])
verify('fractional bound',2.**(-np.arange(1,32)/2),A['bound'])
with sync_playwright() as pw:
 B=pw.chromium.launch(channel='chrome',headless=True);R['Chrome']=B.version
 page=B.new_page(viewport={'width':1000,'height':850})
 for name in F:
  svg=f/('ch33-'+name+'.svg'); assert sha(svg)==F[name]['sha256']
  R[name+' svg']=sha(svg)
  page.goto(svg.as_uri());page.locator('svg').screenshot(path=str(d/('ch33-review-'+name+'.png')))
 B.close()
assert R['data']==sha(p)
print(R);(d/('ch33-review-figures-'+R['data'][:8]+'.json')).write_text(json.dumps(R,indent=2),'utf8')
import re
for p in (r/'figures').glob('ch33-*.svg'):
 name=p.stem[5:];A=F[name]['data']
 doc=ET.parse(p);G={i.get('id'):i for i in doc.iter() if i.get('id')}
 def elems(group,t):return list(G[group].iter('{http://www.w3.org/2000/svg}'+t))
 def scale(ax,grid):
  pts=[float(i.get('xy'[(ax+1)%2])) for i in elems('matplotlib.axis_'+str(ax),'use')]
  assert len(pts)>=len(grid)
  fit=np.polyfit(grid,pts[:len(grid)],1)
  verify(name+' scale '+str(ax),np.polyval(fit,grid),pts[:len(grid)],2e-5)
  return lambda arr:np.polyval(fit,arr)
 def curve(id,x,y):
  raw=elems('line2d_'+str(id),'path')[0].get('d')
  V=np.array([float(v) for v in re.findall(r'-?[0-9]+(?:\.[0-9]+)?',raw)]).reshape(-1,2)
  verify(name+' x '+str(id),V[:,0],np.interp(V[:,0],x,x),2e-5)
  verify(name+' y '+str(id),V[:,1],np.interp(V[:,0],x,y),.001)
  verify(name+' piecewise '+str(id),np.interp(x,V[:,0],V[:,1]),y,.12)
 def bars(id,x,ylo,yhi):
  pts=np.array([[float(v) for v in re.findall(r'-?[0-9]+(?:\.[0-9]+)?',path.get('d'))]for path in elems('LineCollection_'+str(id),'path')])
  verify(name+' SE '+str(id),pts,np.array([x,ylo,x,yhi]).T,1e-5)
 if name=='profiles':
  x=scale(3,np.arange(0,161,20))(np.arange(1,161))
  curve(17,x,scale(2,np.arange(7)*.002)(A['clean_probability']))
  curve(33,x,scale(4,np.arange(-27,0,5))(np.log10(np.maximum(A['random_probability'],1e-30))))
 if name=='spreading':
  x=scale(5,np.arange(5)*10)(A['times']);y=scale(6,np.arange(9)*500)
  for i,data in enumerate([A['clean_MSD'],2*np.array(A['times'])**2,A['disorder_MSD']]):curve(39+i,x,y(data))
 if name=='transmission':
  x=scale(1,np.arange(7)*20)(A['lengths']);y=scale(2,np.arange(-250,1,50))
  for i,l in enumerate(['1','8']):
   q=A['results'][l];m=np.array(q['mean_log_T']);s=np.array(q['SE_log_T'])
   curve(14+i,x,y(q['log_mean_T']));curve(16+i,x,y(m));bars(i+1,x,y(m-s),y(m+s))
 if name=='fractional':
  x=scale(1,np.arange(7)*5)(np.arange(31));y=scale(2,np.arange(-7,1))
  curve(72,x,y(np.log10(A['bound'])))
  m=np.array(A['mean']);s=np.array(A['SE']);bars(1,x,y(np.log10(m-s)),y(np.log10(m+s)))
  verify('fractional markers',[float(u.get('y')) for u in elems('line2d_73','use')],y(np.log10(m)),1e-5)
(d/('ch33-review-svg-'+R['data'][:8]+'.json')).write_text(json.dumps(R,indent=2),'utf8')
from PIL import Image
import io,base64
from matplotlib import colormaps
images=list(ET.parse(f/'ch33-spreading.svg').iter('{http://www.w3.org/2000/svg}image'))
A=F['spreading']['data'];v=np.array(A['disorder']);n=len(v);x=np.arange(n)-n//2
for image,V,name in zip(images,[v*0,v],['clean','disorder']):
 data=image.get('{http://www.w3.org/1999/xlink}href').split(',')[1]
 pixels=np.asarray(Image.open(io.BytesIO(base64.b64decode(data))))[:,:,:3].astype(int)
 assert 'scale(1 -1)' in image.get('transform')
 h,w=pixels.shape[:2]
 H=diags([-np.ones(n-1),V,-np.ones(n-1)],[-1,0,1]); W=expm_multiply(-1j*H,(x==0).astype(complex),start=0,stop=45,num=91)
 color=colormaps['magma'](np.minimum(1.,abs(W)**2/.1),bytes=True)[:,:,:3].astype(int)
 rows=np.floor((np.arange(h)+.5)*301/h).astype(int)
 cols=np.rint((np.arange(w)+.5)*90/w).astype(int)
 nearest=np.min(np.array([np.max(abs(color[np.clip(cols+dc,0,90)[None,:],np.clip(rows+dr,0,300)[:,None]]-pixels),axis=2)for dr in [-1,0,1]for dc in [-1,0,1]]),axis=0)
 verify(name+' heatmap RGB ±1 cell',nearest,0,2)
(d/('ch33-review-svg-'+R['data'][:8]+'.json')).write_text(json.dumps(R,indent=2),'utf8')
