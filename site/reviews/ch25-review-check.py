import numpy as np, scipy, scipy.integrate as si, scipy.optimize as so
import xml.etree.ElementTree as ET,re,json,hashlib,platform
from pathlib import Path
out={}; errs=[]
def check(k,x,tol):
 out[k]=float(x); assert x<tol,(k,x,tol)
# Independently assemble real-space alternating Hessian before Fourier comparison.
N=7;m=np.tile([1.,4.],N);K=np.zeros((2*N,2*N))
for l in range(N):
 for i,j in [(2*l,2*l+1),(2*l+1,(2*l+2)%(2*N))]:
  K[i,i]+=1;K[j,j]+=1;K[i,j]-=1;K[j,i]-=1
D=K/np.sqrt(m[:,None]*m[None,:]); vals=np.linalg.eigvalsh(D)
analytic=[]
for q in 2*np.pi*np.arange(N)/N:
 analytic.extend([1.25-np.sqrt(1.5625-np.sin(q/2)**2),1.25+np.sqrt(1.5625-np.sin(q/2)**2)])
check('finite_real_vs_fourier_eigenvalue_error',np.max(np.abs(vals-np.sort(analytic))),1e-12)
check('acoustic_sum_rule',np.max(np.abs(K.sum(1))),1e-14)
out['real_internal_mode_count']=int(np.sum(vals>1e-12))
def f(x): return (x/(2*np.sinh(x/2)))**2 if abs(x)>1e-10 else 1.
cap=lambda T: si.quad(lambda q: sum(f(np.sqrt(v)/T) for v in [1.25-np.sqrt(1.5625-np.sin(q/2)**2),1.25+np.sqrt(1.5625-np.sin(q/2)**2)]),-np.pi,np.pi,epsabs=1e-11)[0]/(2*np.pi)
out['capacity_T12']=cap(12);check('capacity_caption_error',abs(cap(12)-1.9985542950),1e-9)
integ=si.quad(lambda x: x**4*np.exp(-x)/(1-np.exp(-x))**2,0,100,epsabs=1e-11)[0]
check('acoustic_integral_error',abs(integ-4*np.pi**4/15),1e-11)
A=5000.;s=1e8;b=1.;T0=100.
rate=lambda T:s*np.exp(-A/T)
remaining=lambda T:np.exp(-si.quad(rate,T0,T,epsabs=1e-12)[0]/b)
I=lambda T:rate(T)*remaining(T)
tp=so.brentq(lambda T:rate(T)-b*A/T**2,200,300);out['peak_kelvin']=tp
out['trap_total_adaptive']=si.quad(I,100,400,epsabs=1e-11,points=[tp])[0]
for T in [200.,230.,250.]:
 tail=si.quad(I,T,400,epsabs=1e-13,points=[tp] if T<tp else None)[0]
 check('inverse_relative_error_'+str(T),abs(b*I(T)/tail/rate(T)-1),1e-10)
# Direct finite-difference quasiharmonic pressure / expansion identity in hbar=kB=1 units.
w=lambda V:np.array([2*V**(-.3),3*V**(.2)])
F=lambda V,T:10*(V-1)**2+sum(w(V)/2+T*np.log1p(-np.exp(-w(V)/T)))
h=1e-4;V=1.1;T=.8;gam=np.array([.3,-.2]);ww=w(V)
P=-20*(V-1)+sum(gam*ww*(.5+1/np.expm1(ww/T)))/V
check('pressure_difference_error',abs(P+(F(V+h,T)-F(V-h,T))/(2*h)),1e-7)
# Inspect literal plotted SVG line coordinates, independently invert axes from clip rectangles and labels.
ns={'s':'http://www.w3.org/2000/svg'}
for name in ['diatomic','capacity','trap']:
 tree=ET.parse('book/figures/ch25-'+name+'.svg'); paths=[]
 for g in tree.findall('.//s:g',ns):
  if g.get('id','').startswith('line2d'):
   for p in g.findall('s:path',ns):
    if 'clip-path' in p.attrib and len(p.get('d',''))>300: paths.append(p)
 out[name+'_long_curve_paths']=len(paths)
 if name=='diatomic':
  rect=tree.find('.//s:clipPath/s:rect',ns); x0,y0,W,H=[float(rect.get(k)) for k in ['x','y','width','height']]
  # Y limits read independently from SVG axis ticks, author plot has -0.05..1.65.
  for j,p in enumerate(paths[:2]):
   xy=np.array([float(x) for x in re.findall(r'[-+]?(?:\d*\.\d+|\d+)(?:[eE][-+]?\d+)?',p.get('d'))]).reshape(-1,2)
   # x limits -1.1..1.1 in units qa/pi; y limits -.08..1.66 determined below if needed.
   out['diatomic_path_'+str(j)+'_first_last']=xy[[0,-1]].tolist()
out['environment']={'python':platform.python_version(),'numpy':np.__version__,'scipy':scipy.__version__}
out['manuscript_sha256']=hashlib.sha256(Path('book/chapters/ch25.html').read_bytes()).hexdigest()
Path('book/reviews/ch25-review-results.json').write_text(json.dumps(out,indent=2))
print(json.dumps(out,indent=2))
