"""C15 repair recheck. Exact, deterministic, a=1. Run from any directory."""
from pathlib import Path
import sys, json, hashlib, subprocess
import sympy as s
P=Path(__file__).resolve()
B=P.parents[1]
def hashes():
 return {p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in [B/'chapters/ch15.html',*sorted((B/'figures').glob('ch15-*'))]}
data={'inputs':hashes(),'python':sys.version,'sympy':s.__version__}
# Signed amplitudes, using j' - j = d. Check each target/source matrix entry via both ladders.
def amp(j,m,d,q):
 if abs(m)>j or abs(m+q)>j+d or abs(q)>1:return 0
 if d==0:return m if q==0 else -q*s.sqrt((j-q*m)*(j+q*m+1)/2)
 k=j+(d+1)//2
 return s.sqrt(k*k-m*m) if q==0 else d*s.sqrt((k+d*q*m)*(k+d*q*m+d)/2)
def ladder(j,m,t):
 return s.sqrt((j-t*m)*(j+t*m+1))
count=0
for h in range(17):
 j=s.Rational(h,2)
 for d in (-1,0,1):
  if j+d<abs(j-1):continue
  for m in [j-i for i in range(h+1)]:
   for q in (-1,0,1):
    for t in (-1,1):
     assert s.expand(ladder(j+d,m+q,t)*amp(j,m,d,q)-ladder(j,m,t)*amp(j,m+t,d,q)-ladder(s.S(1),q,t)*amp(j,m,d,q+t))==0
     count+=1
data['ladder_entries']=count
x=s.symbols('x')
for l in range(13):
 for m in range(l+1):
  f=lambda k:s.diff(s.legendre(k,x),x,m) if k>=m else 0
  assert s.expand((2*l+1)*x*f(l)-(l-m+1)*f(l+1)-(l+m)*f(l-1))==0
data['legendre_cases']=91
# Leibniz expansion, falling/rising products, no logarithmic derivative algorithm.
n=s.symbols('n',positive=True)
data['moment_ratios']={}
for r,l,coeffs,target in [(1,1,[0,1],2*n**2/(n**2-1)),(2,0,[0,0,0,1],64*n**4/(n**2-4)**2),(2,1,[0,2,-1],16*n**2/(n**2-4)),(2,2,[0,1],4*n**2/(n**2-4))]:
 p=n-l-1;z=1/n+s.Rational(1,r)
 D=sum(c*sum((-1)**i*s.binomial(k,i)*s.ff(p,i)*s.rf(n+l+1,k-i)/(z-2/n)**i/z**(k-i) for i in range(k+1)) for k,c in enumerate(coeffs))
 assert s.factor(D-target)==0
 data['moment_ratios'][str((r,l))]=str(s.factor(D))
# Execute earlier independent reviewers' checks without modifying their reports.
for name in ['exact','symbolic']:
 src=P.with_name('ch15-review-'+name+'.py')
 cmd='__file__='+repr(str(P.with_name('ch15-recheck-'+name+'.py')))+'\n'+src.read_text(encoding='utf8')
 got=subprocess.run([sys.executable,'-c',cmd],capture_output=True,text=True,check=True)
 data[name]=got.stdout if name=='symbolic' else json.loads(P.with_name('ch15-recheck-exact.json').read_text())
print(data['inputs'],count,data['moment_ratios'],data['symbolic'])
# Literal state rows transcribed from images of III 468-469. Zero dash rows excluded.
import re
raw="""111011 2 729,102002 3 2304,201101 4 1681,201011 8 1
003002 0 4608,111002 0 882,102101 1 1936,102011 5 16,201002 6 18
112002 0 0,211101 2 9,211011 6 81,202002 8 384,301101 10 361,301011 14 1
112011 2 72,103002 4 384,211002 4 72,202101 6 294,202011 10 6,301002 12 8
221011 2 15625,212002 5 19200,311101 8 1521,311011 12 16641,302002 15 115200,401101 18 131769,401011 22 729
113002 0 115200,221002 0 26450,212101 3 46128,212011 7 5808,203002 10 76800,311002 10 11250,302101 13 88232,302011 17 2592,401002 20 4050
222002 0 0,321101 4 8,321011 8 32,312002 12 72,411101 16 18,411011 20 18,402002 24 180,501101 28 242,501011 32 2
222011 2 36,213002 6 162,321002 6 36,312101 10 98,312011 14 2,303002 18 90,411002 18 9,402101 22 125,402011 26 5,501002 30 9"""
doc=(B/'chapters/ch15.html').read_text(encoding='utf8')
found=re.findall(r'(\d{3})→(\d{3}), (\d+):(\d+)',doc.replace('<strong>',''))
assert [a+b+' '+c+' '+d for a,b,c,d in found]==raw.replace('\n',',').split(',')
data['literal_sums']=[sum(int(v)//(1+(k=='0')) for _,k,v in [t.split() for t in row.split(',')]) for row in raw.splitlines()]
assert data['literal_sums']==[4715,4715,836,836,300685,305685,572,572]
assert '83232' in doc and '0.0008312' in doc
# Exact origin decomposition spot checks. Coordinates and lengths in atomic units.
x,y,z=s.symbols('x y z',real=True)
X=(x,y,z)
r=s.sqrt(sum(t*t for t in X))
def lap(f):return sum(s.diff(f,t,2) for t in X)
def euler(f):return sum(t*s.diff(f,t) for t in X)
def B_i(f,t):return -t*lap(f)+euler(s.diff(f,t))+s.diff(f,t)
for l,H in enumerate([1,x,x*y,x*y*z]):
 F=1-r/s.Integer(l+1)+r**2
 for t in X:
  predicted=(l*F+r*(-s.Rational(1,l+1)+2*r))*s.diff(H,t)-(l+1)*t*H*(-s.Rational(1,l+1)+2*r)/r
  assert s.simplify(B_i(H*F,t)-predicted)==0
data['origin_identities']=12
# Exact Schur test. The first two levels share a slope. One is coupled to the gap state.
eps=s.Rational(1,16)
H0=s.diag(0,0,1)
W=s.Matrix([[1,0,1],[0,1,0],[1,0,0]])
M=(1+s.sqrt(5))/2
for t in (eps,-eps):
 eig=sorted((H0+t*W).eigenvals().keys(),key=float)
 assert max(abs(e-t) for e in eig[:2])<=2*t*t*M*M
 assert abs(t)*M<s.Rational(1,8)
data['schur_signed_tests']=2

j,m=s.symbols('j m',real=True)
for d,g in [(-1,(j+m-1)*(j-m+1)+(j-m-1)*(j+m+1)),(0,(j+m)*(j-m+1)*(m-1)+(j-m)*(j+m+1)*(m+1)),(1,(j+m)*(j-m+2)+(j-m)*(j+m+2))]:
 C=(j+d)*(j+d+1)+j*(j+1)-2*m*m-2
 assert s.expand(g-(m if d==0 else 1)*C)==0
data['zero_component_polynomial_residuals']=[0,0,0]
assert hashes()==data['inputs']
P.with_suffix('.json').write_text(json.dumps(data,indent=2))
