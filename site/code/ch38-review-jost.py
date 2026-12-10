"""Reviewer route: Frobenius in physical components and Tricomi outgoing matching."""
from pathlib import Path
import mpmath as m,json
m.mp.dps=52
base=Path(__file__).resolve().parents[1]/'research'
src=json.loads((base/'ch38-coulomb-results.json').read_text('utf8'))
rows=[];shell=[];ode=json.loads((base/'ch38-computed-results.json').read_text('utf8'))['charged_shell_outgoing_samples']
for d in src['radial_tests']+[dict(g=x,p=1.1,R=.02) for x in (-.6,.8659)]+[dict(g=.6,p=m.sqrt(3),R=.02,match=True)]:
 g,p,R=[m.mpf(str(d[k])) for k in ('g','p','R')]
 E=m.sqrt(1+p*p);A=m.sqrt(E+1);B=p/A;h=m.sqrt(1-g*g);eta=g*E/p
 a=h-1j*eta;b=2*h+1;z=-2j*p*R
 f=4*(2*p*R)**(2*h-2)*m.exp(m.pi*eta)*abs(m.gamma(h+1j*eta)/m.gamma(b))**2
 sums=[0]*4
 for k in [-1,1]:
  c=-k+1j*g/p
  scale=(2*p*R)**h*m.exp(1j*p*R-1j*m.pi*a/2)
  u=scale*m.hyperu(a,b,z)
  v=a*(u-z*scale*m.hyperu(a+1,b+1,z))/c
  assert abs(abs(u)**2-abs(v)**2-1)<1e-36
  def factor(G,F):
   t=(G/A-1j*F/B)/2
   D=u.conjugate()*t-v.conjugate()*t.conjugate()
   return 1/(8*p*p*E*abs(D)**2*R**2)
  M=m.matrix([[-k,g],[-g,k]]);N=m.matrix([[0,E+1],[1-E,0]])
  init=m.matrix([g,h+k])*R**h
  y=term=init
  for j in range(1,40):
   term=m.inverse((j+h)*m.eye(2)-M)*N*term*R;y=y+term
  l=factor(*y)
  sums[0]+=l*m.fdot(y,y);sums[1]+=l*m.fdot(init,init);sums[2]+=l*init[int(k>0)]**2
  if g>0:
   Ep=E+g/R;q=m.sqrt(Ep**2-1);x=q*R
   j0=m.sin(x)/x;j1=(j0-m.cos(x))/x
   G,F=(j0,-q*j1/(Ep+1)) if k<0 else (j1,q*j0/(Ep+1))
   if d.get('match'):
    raw=R*(G/A-1j*F/B)/2
    J=u.conjugate()*raw-v.conjugate()*raw.conjugate()
    for rec in ode:
     if rec['kappa']!=k:continue
     Z=m.mpc(rec['outgoing_D_real'],rec['outgoing_D_imag'])
     residual=float(abs(Z/J-1))
     assert residual < rec['relative_vector_tail_bound']
     shell.append(dict(k=k,r=rec['outer_radius'],J=str(J),relative=residual))
   sums[3]+=factor(G,F)*(G**2+F**2)
 assert abs(sums[1]/f-1)<1e-35 and abs(sums[2]/f-(1+h)/2)<1e-35
 if 'bound' in d:
  assert abs(float(sums[0])/d['exact_twochannel_factor']-1)<5e-14 and abs(sums[0]/f-1)<d['bound']
 rows.append(dict(g=float(g),p=float(p),R=float(R),point=float(sums[0]),leading=float(f),shell=float(sums[3]) if g>0 else None))
for X in [m.mpf('.01'),m.mpf(2),m.mpf(3),m.mpf(9)]:
 W=m.sqrt(1+X*X)
 for n,z in enumerate([2*(W-1)/3-X**2/3+X**4/12,-X/4-X**3/12+X**5/30+W*m.asinh(X)/4],1):
  assert abs(z-m.quad(lambda x:x**n*(W-m.sqrt(1+x*x))**2,[0,X]))<1e-45
print(rows)
(base/'ch38-review-jost.json').write_text(json.dumps(dict(mpmath=m.__version__,dps=m.mp.dps,rows=rows,shell=shell),indent=2),'utf8')
