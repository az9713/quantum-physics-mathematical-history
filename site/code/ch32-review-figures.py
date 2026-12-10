"""Independent C32 data reconstruction and actual SVG line-vertex checks."""
from pathlib import Path
import json, re, hashlib, xml.etree.ElementTree as ET
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import quad
from scipy.optimize import brentq
import mpmath as mp
B=Path(__file__).resolve().parents[1]
d=json.loads((B/'research/ch32-figure-data.json').read_text())
out={'sha256':hashlib.sha256((B/'chapters/ch32.html').read_bytes()).hexdigest(),'data_checks':{},'svg_checks':[]}
def ck(name,a,b,tol=2e-10):
 e=float(np.max(np.abs(np.array(a)-np.array(b))));assert e<tol,(name,e);out['data_checks'][name]=e
s=d['spectral'];x=np.array(s['energy_grid']);z=x+.03j
for f in s['finite']:
 n=f['N'];e=np.linspace(-1+1/n,1-1/n,n);h=np.diag(np.r_[0.,e]);h[0,1:]=h[1:,0]=np.sqrt(1.6/(np.pi*n));v,u=eigh(h)
 ck('star levels '+str(n),f['energy_levels'],v);ck('star weights '+str(n),f['weights'],u[0]**2)
 yy=np.sum((u[0]**2)[None,:]*.03/(np.pi*((x[:,None]-v)**2+.03**2)),axis=1)
 ck('finite density '+str(n),f['density_at_eta'],yy)
ck('continuum density',s['continuum_at_eta'],-np.imag(1/(z-.8/np.pi*np.log((z+1)/(z-1))))/np.pi)
rho=lambda t:.8/(np.pi*((t-.8/np.pi*np.log(abs((t+1)/(t-1))))**2+.8**2))
ep=brentq(lambda t:t-.8/np.pi*np.log((t+1)/(t-1)),1+1e-12,2);wp=1/(1+1.6/(np.pi*(ep*ep-1)));mass=quad(rho,-1,1,epsabs=2e-12,epsrel=2e-12)[0]
ck('exterior poles',s['exterior_poles'],[-ep,ep]);ck('exterior weights',s['exterior_weights'],[wp,wp]);cc=[];previous=None
for t in s['cdf_x']:
 band=0 if t<=-1 else mass if t>=1 else quad(rho,-1,t,epsabs=1e-11,epsrel=1e-11)[0]
 value=band+wp*(t>s['exterior_poles'][0])+wp*(t>s['exterior_poles'][1])
 if previous==t and abs(abs(t)-ep)<1e-10:value+=wp
 cc.append(value);previous=t
ck('continuum CDF including atoms',s['cdf'],cc)
hh=d['HF'];n=np.array(hh['n']);ck('HF x',hh['x_critical'],n-np.sin(2*np.pi*n)/(2*np.pi));ck('HF y',hh['piGamma_over_U_critical'],np.sin(np.pi*n)**2)
ms=[0 if a<=1 else brentq(lambda m:np.tan(np.pi*m/2)-np.pi*a*m/2,1e-7,.999999) for a in hh['alpha']]
ck('HF roots',hh['polarization_positive'],ms)
loc=d['local'];r=np.array(loc['v_over_U']);ck('local gap',loc['exact_gap_over_U'],16*r*r/(np.sqrt(1+64*r*r)+1));ck('local second',loc['second_order_over_U'],8*r*r);ck('local bound',loc['gap_error_upper_over_U'],128*r**4)
# Independent tensor-product fermions and impurity spin, with bath onsite gap .8.
f=[]
for j in range(4):
 a=np.zeros((16,16))
 for k in range(16):
  if k>>j&1:a[k^(1<<j),k]=(-1)**((k&((1<<j)-1)).bit_count())
 f.append(a)
pa=[np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
sp=[sum(p[a,b]*f[a].T@f[b] for a in range(2) for b in range(2))/2 for p in pa]
ex=sum(np.kron(p/2,s) for p,s in zip(pa,sp));num=[a.T@a for a in f]
rest=np.kron(np.eye(2),.8*(num[2]+num[3])+.05*sum(f[a].T@f[a+2]+f[a+2].T@f[a] for a in range(2)))
proj=np.kron(np.eye(2),num[0]+num[1]-2*num[0]@num[1])@(.25*np.eye(32)-ex)
probs=[]
for j in loc['Kondo_box_J_over_reference']:
 _,u=eigh(j*ex+rest);probs.append(float(np.real(u[:,0].conj()@proj@u[:,0])))
ck('Kondo singlet probabilities',loc['singlet_probability'],probs)
jj=np.array(loc['Kondo_box_J_over_reference']);lower=1/(1+(.1/(np.minimum(.75*jj,.8)-.1))**2);ck('Kondo lower bound',loc['proved_lower_bound'],lower)
sc=d['scaling'];C=.8187801401720233;tt=np.array(sc['temperature_over_D']);L=[quad(lambda u:np.tanh(u)/u if u else 1,0,1/(2*t),epsabs=2e-11)[0] if t>.001 else np.log(1/(2*t))+C for t in tt];ck('thermal integral',sc['L'],L)
for fl in sc['flows']:ck('flow '+str(fl['g0']),fl['g'],fl['g0']/(1-fl['g0']*np.array(fl['ell'])))
o=d['orthogonality'];mp.mp.dps=65;a=mp.mpf(str(o['alpha']));c=a*a
lc=-c*(mp.euler+1)-mp.fsum(c**k*mp.zeta(2*k-1)/k for k in range(2,90));amps=[];errs=[]
for N in o['N']:
 lf=N*mp.log(mp.sin(mp.pi*a)/(mp.pi*a))-mp.fsum((N-j)*mp.log1p(-c/j**2) for j in range(1,N));amps.append(float(mp.exp(lf)));errs.append(float(abs(lf+c*mp.log(N)-lc)))
ck('overlap amplitude high precision',o['amplitude'],amps,2e-11);ck('overlap logarithmic remainder',o['log_remainder'],errs,2e-10)
ch=d['chain'];ee=np.array(ch['energies_over_D']);w=np.array(ch['weights']);basis=[np.sqrt(w)];bet=[]
for k in range(len(w)-1):
 v=ee*basis[-1]
 for _ in range(2):
  for u in basis:v-=np.dot(u,v)*u
 b=np.linalg.norm(v);bet.append(b);basis.append(v/b)
ck('finite chain hopping',ch['chain_hopping_over_D'],bet)
# Validate saved SVG line vertices against validated data (Matplotlib may simplify).
ns={'s':'http://www.w3.org/2000/svg'}
def svg(name,axno,curves,xlim,ylim,logx=False,logy=False):
 root=ET.parse(B/f'figures/ch32-{name}.svg').getroot();ax=root.find(f'.//s:g[@id="axes_{axno}"]',ns)
 patch=next(g for g in list(ax) if g.get('id','').startswith('patch_'));coords=np.array(re.findall(r'[-+]?\d*\.?\d+(?:e[-+]?\d+)?',patch.find('s:path',ns).get('d')),float).reshape(-1,2);xmin,ymin=coords.min(axis=0);xmax,ymax=coords.max(axis=0)
 paths=[]
 for g in list(ax):
  if not g.get('id','').startswith('line2d_'):continue
  for p in g.findall('s:path',ns):
   if p.get('clip-path') and any(col in p.get('style','') for col in ['#a9d8ef','#dec48e','#c9b3e8']):paths.append(p)
 assert len(paths)>=len(curves),(name,axno,len(paths))
 xx=np.log10(xlim) if logx else np.array(xlim);yy=np.log10(ylim) if logy else np.array(ylim)
 for p,(xs,ys) in zip(paths,curves):
  xs=np.log10(xs) if logx else np.array(xs);ys=np.log10(ys) if logy else np.array(ys)
  expect=np.c_[xmin+(xs-xx[0])/(xx[1]-xx[0])*(xmax-xmin),ymax-(ys-yy[0])/(yy[1]-yy[0])*(ymax-ymin)]
  actual=np.array(re.findall(r'[-+]?\d*\.?\d+(?:e[-+]?\d+)?',p.get('d')),float).reshape(-1,2)
  error=max(np.min(np.linalg.norm(expect-v,axis=1)) for v in actual);assert error<3e-5,(name,axno,error)
  out['svg_checks'].append({'figure':name,'axes':axno,'vertices':len(actual),'pixel_error':float(error)})
svg('hf',1,[(hh['x_critical'],hh['piGamma_over_U_critical'])],[0,1],[0,1.12]);svg('hf',2,[(hh['alpha'],ms),(hh['alpha'],-np.array(ms))],[.2,2.5],[-1,1])
svg('local',1,[(r,loc['exact_gap_over_U']),(r,8*r*r)],[0,.15],[0,.195]);svg('local',2,[(jj,probs),(jj,lower)],[.3,4],[.57,1.015])
curves=[]
for fl in sc['flows']:curves.extend([(fl['ell'],fl['g']),(fl['ell'][-1:],fl['g'][-1:])])
# Marker-only groups have no path and are omitted by the SVG path selector.
svg('scaling',2,[(fl['ell'],fl['g']) for fl in sc['flows']],[0,20.5],[0,.23])
def limits(vals,log=False):
 v=np.concatenate([np.asarray(a).ravel() for a in vals]);v=np.log10(v) if log else v;lo,hi=v.min(),v.max();result=[lo-.05*(hi-lo),hi+.05*(hi-lo)];return 10**np.array(result) if log else result
spec_curves=[(x,np.array(f['density_at_eta'])) for f in s['finite']]+[(x,np.array(s['continuum_at_eta']))]
svg('spectral',1,spec_curves,[-1.4,1.4],limits([y for _,y in spec_curves]))
fv=s['finite'][1];stepsx=np.repeat(np.r_[-1.4,fv['energy_levels'],1.4],2)[1:];stepsy=np.repeat(np.r_[0,np.cumsum(fv['weights']),1],2)[:-1]
svg('spectral',2,[(stepsx,stepsy),(s['cdf_x'],s['cdf'])],[-1.4,1.4],[-.03,1.03])
thermalx=np.log10(1/tt);asym=np.log(1/tt)+C-np.log(2)
svg('scaling',1,[(thermalx,sc['L']),(thermalx,asym)],[0,6],limits([sc['L'],asym]))
N=np.array(o['N']);asy=float(mp.exp(lc))*N**(-float(c))
bo=2*float(c)/N+3*float(c*c)/(2*(1-float(c))*N**2)
svg('orthogonality',1,[(N,o['amplitude']),(N,asy)],limits([N],True),limits([o['amplitude'],asy],True),True,True)
svg('orthogonality',2,[(N,o['log_remainder']),(N,bo)],limits([N],True),limits([o['log_remainder'],bo],True),True,True)
bins=np.arange(ch['M0']);pos=(1+ch['q'])*ch['q']**bins/2;one=(1-ch['q'])*ch['q']**bins/2
svg('chain',1,[(bins,pos),(bins,one)],limits([bins]),limits([pos,one],True),False,True)
svg('chain',2,[(np.arange(1,len(bet)+1),bet)],limits([np.arange(1,len(bet)+1)]),limits([bet],True),False,True)
(B/'reviews/ch32-review-figures-results.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
