from pathlib import Path
import json,hashlib,re,xml.etree.ElementTree as ET
import numpy as np
from scipy.linalg import toeplitz
from scipy.integrate import quad
B=Path(__file__).resolve().parents[1];d=json.loads((B/'code/ch35-results.json').read_text())['data'];out={'sha256':hashlib.sha256((B/'chapters/ch35.html').read_bytes()).hexdigest(),'data_checks':{},'svg':[]};ns={'s':'http://www.w3.org/2000/svg'}
def ck(name,a,b,tol=2e-10):
 e=float(np.max(abs(np.array(a)-np.array(b))));assert e<tol,(name,e);out['data_checks'][name]=e
def axis(name,num):
 root=ET.parse(B/f'figures/ch35-{name}.svg').getroot();ax=root.find(f'.//s:g[@id="axes_{num}"]',ns);patch=next(g for g in list(ax) if g.get('id','').startswith('patch_'));co=np.array(re.findall(r'[-+]?\d*\.?\d+(?:e[-+]?\d+)?',patch.find('s:path',ns).get('d')),float).reshape(-1,2);lo=co.min(axis=0);hi=co.max(axis=0);return ax,lo,hi
def xy(co,lo,hi,xlim,ylim,logy=False):
 x=xlim[0]+(co[:,0]-lo[0])/(hi[0]-lo[0])*(xlim[1]-xlim[0]);yl=np.log10(ylim) if logy else np.array(ylim);y=yl[0]+(hi[1]-co[:,1])/(hi[1]-lo[1])*(yl[1]-yl[0]);return x,10**y if logy else y
def paths(ax):
 return [p for g in list(ax) if g.get('id','').startswith('line2d_') for p in g.findall('s:path',ns) if p.get('clip-path') and any(c in p.get('style','') for c in ['#60a5fa','#fbbf24','#f472b6','#ffffff'])]
def vertices(p):return np.array(re.findall(r'[-+]?\d*\.?\d+(?:e[-+]?\d+)?',p.get('d')),float).reshape(-1,2)
def match(name,num,curves,xlim,ylim,logy=False):
 ax,lo,hi=axis(name,num);ps=paths(ax);assert len(ps)>=len(curves),(name,len(ps))
 for p,(x,y) in zip(ps,curves):
  x=np.array(x);y=np.array(y);yl=np.log10(ylim) if logy else np.array(ylim);yy=np.log10(y) if logy else y;expected=np.c_[lo[0]+(x-xlim[0])/(xlim[1]-xlim[0])*(hi[0]-lo[0]),hi[1]-(yy-yl[0])/(yl[1]-yl[0])*(hi[1]-lo[1])];actual=vertices(p);err=max(min(np.linalg.norm(expected-v,axis=1)) for v in actual);assert err<4e-5,(name,num,err);out['svg'].append({'figure':name,'axes':num,'vertices':len(actual),'point_error':float(err)})
def lim(values):
 v=np.concatenate([np.asarray(x).ravel() for x in values]);lo,hi=v.min(),v.max();return [lo-.05*(hi-lo),hi+.05*(hi-lo)]
for i,K in enumerate([.3,.8,1.6],1):
 rec=d['chain_'+str(K)];theta=2*np.arccos(np.sqrt(1-np.exp(-4*K))*np.cos((2*np.arange(48)+1)*np.pi/96));ck('chain theta '+str(K),rec['theta'],theta)
 ax,lo,hi=axis('circle',i);group=next(g for g in list(ax) if g.get('id','').startswith('PathCollection_'));actual=np.array([[float(u.get('x')),float(u.get('y'))] for u in group.findall('.//s:use',ns)]);xx,yy=xy(actual,lo,hi,[-1.18,1.18],[-1.18,1.18]);err=float(np.max(np.hypot(xx-np.cos(theta),yy-np.sin(theta))));assert err<2e-8;out['svg'].append({'figure':'circle','axes':i,'markers':len(actual),'data_error':err})
ax,lo,hi=axis('density',1)
for p,K in zip(paths(ax),[.3,.8,1.6]):
 co=vertices(p);inside=(co[:,1]>lo[1]+.01)&(co[:,1]<hi[1]-.01);x,y=xy(co[inside],lo,hi,[0,2],[0,1.7]);theta=x*np.pi;a=np.exp(-2*K);theory=np.sin(theta/2)/(2*np.pi*np.sqrt(np.sin(theta/2)**2-a*a));err=float(max(abs(y-theory)));assert err<2e-5,(K,err);out['svg'].append({'figure':'density','K':K,'vertices':len(x),'data_error':err})
Kc=np.log(1+np.sqrt(2))/2;temps=np.unique(np.r_[np.linspace(.24,1.12,600),1-np.geomspace(1e-14,.04,240),1.]);m=np.array([(1-np.sinh(2*Kc/t)**-4)**.125 if t<1 else 0 for t in temps]);match('order',1,[(temps,m)],lim([temps]),[0,1.04])
curves=[];bounds=[]
for temp in [.7,.9,.98]:
 rec=d['correlations_'+str(temp)];K=Kc/temp;a1=np.exp(-2*K)*np.tanh(K);a2=np.exp(-2*K)/np.tanh(K)
 def ph(q):
  z=np.exp(1j*q);return np.exp((np.log(1-a1*z)+np.log(1-a2/z)-np.log(1-a1/z)-np.log(1-a2*z))/2)
 coeff={k:quad(lambda q:(ph(q)*np.exp(-1j*k*q)).real,0,np.pi,epsabs=2e-12,epsrel=2e-12,limit=200)[0]/np.pi for k in range(-63,64)}
 C=[np.linalg.det(toeplitz([coeff[k] for k in range(r)],[coeff[-k] for k in range(r)])) for r in range(1,65)];M2=(1-np.sinh(2*K)**-4)**.25;ck('correlations '+str(temp),rec['C'],C);ck('order limit '+str(temp),rec['M2'],M2);curves.extend([(np.arange(1,65),C),([0,1],[M2,M2])]);bounds.extend([C])
# axhline uses axes-fraction x coordinates: resolve separately by replacing with xlim.
xl=lim([np.arange(1,65)]);curves=[(xl,y) if len(x)==2 else (x,y) for x,y in curves];match('order',2,curves,xl,lim(bounds))
curves=[]
for L in [4,6,8]:
 rec=d['splitting_'+str(L)];ks=np.array(rec['K']);splits=[]
 for K in ks:
  t=np.arctanh(np.exp(-2*K));gamma=lambda q:np.arccosh(np.cosh(2*K)*np.cosh(2*t)-np.sinh(2*K)*np.sinh(2*t)*np.cos(q));splits.append(.5*(sum(gamma((2*np.arange(L)+1)*np.pi/L))-sum(gamma(2*np.arange(L)*np.pi/L)))+max(0,2*(t-K)))
 ck('log gap '+str(L),rec['splitting'],splits);curves.append((ks,splits))
bulk=2*abs(ks-np.arctanh(np.exp(-2*ks)));curves.append((ks,bulk));match('transfer',1,curves,lim([ks]),[1e-6,3],True)
(B/'reviews/ch35-review-figures-results.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
