"""Independent C19 finite and SVG checks. No author module is imported."""
import json, math, hashlib, platform, itertools
from pathlib import Path
from fractions import Fraction as F
import numpy as np
import xml.etree.ElementTree as ET
base=Path(__file__).resolve().parents[1]
out={'python':platform.python_version(),'numpy':np.__version__,'manuscript_sha256':hashlib.sha256((base/'chapters/ch19.html').read_bytes()).hexdigest()}
s=[np.array(x,complex) for x in [[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]]]
rng=np.random.default_rng(190019)
err=0.
for _ in range(100):
 q=rng.normal(size=4);q/=np.linalg.norm(q);a=q[0];b=q[1:];U=a*np.eye(2)-1j*sum(b[i]*s[i] for i in range(3))
 R=(a*a-b@b)*np.eye(3)+2*np.outer(b,b)+2*a*np.array([[0,-b[2],b[1]],[b[2],0,-b[0]],[-b[1],b[0],0]])
 for k in range(3):err=max(err,np.max(abs(U@s[k]@U.conj().T-sum(R[i,k]*s[i] for i in range(3)))))
 assert np.linalg.det(R)>0
 if a>.1:
  aa=math.sqrt(1+np.trace(R))/2;bb=np.array([R[2,1]-R[1,2],R[0,2]-R[2,0],R[1,0]-R[0,1]])/(4*aa)
  assert np.max(abs(bb-b))<1e-12
out['rotation_max_abs_residual']=float(err)
maxcg=0.;blocks=0
for l in range(13):
 ms=np.arange(-l,l+1);Lz=np.diag(ms);Lp=np.zeros((2*l+1,2*l+1))
 for k,m in enumerate(ms[:-1]):Lp[k+1,k]=math.sqrt((l-m)*(l+m+1))
 Lx=(Lp+Lp.T)/2;Ly=(Lp-Lp.T)/2j
 K=sum(np.kron(L,sig) for L,sig in zip([Lx,Ly,Lz],s))
 Jp=np.kron(Lp,np.eye(2))+np.kron(np.eye(2*l+1),np.array([[0,1],[0,0]]))
 states={}
 for branch in [1,-1]:
  j=l+branch*.5
  if j<0:continue
  for M in np.arange(-j,j+1):
   v=np.zeros(2*(2*l+1));A=math.sqrt((l+M+.5)/(2*l+1));B=math.sqrt((l-M+.5)/(2*l+1))
   if abs(M-.5)<=l:v[2*int(M-.5+l)]=A if branch==1 else -B
   if abs(M+.5)<=l:v[2*int(M+.5+l)+1]=B if branch==1 else A
   states[branch,M]=v
   maxcg=max(maxcg,float(np.max(abs(K@v-(l if branch==1 else -l-1)*v))))
   blocks+=1
  for M in np.arange(-j,j):
   maxcg=max(maxcg,float(np.max(abs(Jp@states[branch,M]-math.sqrt((j-M)*(j+M+1))*states[branch,M+1]))))
 V=np.stack(list(states.values()),axis=1);assert np.max(abs([email omitted](V.shape[1])))<1e-12
assert maxcg<1e-12
out['CG']={'states_l0_through12':blocks,'max_eigen_ladder_residual':maxcg}
rows=[]
for branch in [-1,1]:
 j=F(1)+F(branch,2);gi=F(1)+F(branch,3)
 for M in [(-j+i) for i in range(int(2*j)+1)]:
  for sf in [F(1,2),F(-1,2)]:
   ml=M-sf
   if abs(ml)>1:continue
   A2=(F(3,2)+M)/3;B2=(F(3,2)-M)/3
   weight= (A2 if sf>0 else B2) if branch==1 else (B2 if sf>0 else A2)
   if weight:rows.append([str(j),str(M),str(sf),str(sf-M),str(gi*M-2*sf),str(weight)])
 assert sum(F(r[-1]) for r in rows if r[0]==str(j))==2*j+1
out['independent_sticks']=rows
ns={'s':'http://www.w3.org/2000/svg'}
root=ET.parse(base/'figures/ch19-zeeman.svg').getroot();sticks=[]
for e in root.findall('.//s:line',ns):
 if e.get('stroke-width')=='4':
  x=float(e.get('x1'));y1=float(e.get('y1'));y2=float(e.get('y2'));panel='1/2' if y1==255 else '3/2'
  sticks.append((panel,(x-80)/157.5-2,(y1-y2)/150))
# Identify thick colored sticks independent of style convention if width differs.
if not sticks:
 for e in root.findall('.//s:line',ns):
  if e.get('stroke') in ['#6ccaff','#ffd07a'] and float(e.get('x1'))==float(e.get('x2')):
   y1=float(e.get('y1'));y2=float(e.get('y2'));sticks.append(('1/2' if y1==255 else '3/2',(float(e.get('x1'))-80)/157.5-2,(y1-y2)/150))
expected=sorted((r[0],float(F(r[4])),float(F(r[5]))) for r in rows)
assert len(sticks)==10,(len(sticks),sticks)
res=max(max(abs(a[1]-b[1]),abs(a[2]-b[2])) for a,b in zip(sorted(sticks),expected));assert res<1e-5
out['SVG_sticks_max_data_residual']=res
root=ET.parse(base/'figures/ch19-rotation.svg').getroot();curves=root.findall('.//s:polyline',ns);res=0;points=0
for curve,frequency in zip(curves,[.5,1.]):
 for pair in curve.get('points').split():
  x,y=map(float,pair.split(','));theta=(x-65)/660*4*math.pi;pred=190-125*math.cos(frequency*theta)
  res=max(res,abs(y-pred));points+=1
assert len(curves)==2 and res<.01
out['SVG_rotation']={'vertices':points,'max_vertical_pixel_residual':res}
out['rounding']=[]
for a,b,p in [('2351.40','2351.54','2.50'),('2175.72','2175.84','2.64'),('2126.30','2126.42','2.66'),('2056.65','2056.77','2.60'),('2033.23','2033.34','2.66')]:
 a,b,p=map(F,[a,b,p]);d=F(1,200);mid=10**8*(1/a-1/b);lo=10**8*(1/(a+d)-1/(b-d));hi=10**8*(1/(a-d)-1/(b+d))
 assert max(lo,p-d)<min(hi,p+d)
 out['rounding'].append({'mid':float(mid),'lo':float(lo),'hi':float(hi),'three_number_rounding_compatible':True})
out['core_y']=[math.sqrt(1-(z/137)**2) for z in [55,79,80]]
# Antisymmetrizer and Gram identity on full d=3, N=3 tensor space.
d=3;N=3;tuples=list(itertools.product(range(d),repeat=N));idx={t:i for i,t in enumerate(tuples)};anti=np.zeros((d**N,d**N))
for perm in itertools.permutations(range(N)):
 sign=(-1)**sum(perm[i]>perm[j] for i in range(N) for j in range(i+1,N))
 for col,t in enumerate(tuples):anti[idx[tuple(t[perm[i]] for i in range(N))],col]+=sign/math.factorial(N)
assert np.max(abs(anti@anti-anti))<1e-14 and np.max(abs(anti.T-anti))==0
fs=rng.normal(size=(N,d))+1j*rng.normal(size=(N,d));prod=fs[0]
for f in fs[1:]:prod=np.kron(prod,f)
val=math.factorial(N)*np.vdot(anti@prod,anti@prod);gram=np.linalg.det(fs.conj()@fs.T)
assert abs(val-gram)<1e-10
out['antisymmetrizer']={'rank':int(np.linalg.matrix_rank(anti)),'Gram_residual':float(abs(val-gram))}
# Direct diagonalization and remainder check, dimensionless a=1.
worst=0.
for l in range(1,12):
 D=l+.5
 for M in np.arange(-l+.5,l,1):
  C=math.sqrt(D*D-M*M)
  for dval in [-2,-.1,1,3]:
   for b in np.linspace(-D/(2*abs(dval)),D/(2*abs(dval)),31):
    H=( -.25+b*M)*np.eye(2)+.5*np.array([[M+dval*b,C],[C,-M-dval*b]])
    exact=np.linalg.eigvalsh(H)
    for index,sgn in [(0,-1),(1,1)]:
     linear=-.25+sgn*D/2+b*(M+sgn*dval*M/(2*D));error=abs(exact[index]-linear);bound=2*dval*dval*b*b/D
     assert error<=bound+1e-12
     if bound>1e-14:worst=max(worst,error/bound)
out['finite_field_remainder_max_bound_fraction']=worst
out['status']='all independent finite checks passed; not universal proofs'
(base/'reviews/ch19-review-results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))


