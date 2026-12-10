"""Independent matrix/bilinear check of the on-shell numerator reduction."""
from pathlib import Path
import json,sympy as s,mpmath as mp
I=s.I
pauli=[s.Matrix([[0,1],[1,0]]),s.Matrix([[0,-I],[I,0]]),s.diag(1,-1)]
g=[s.diag(1,1,-1,-1)]
for a in pauli:g.append(s.BlockMatrix([[s.zeros(2),a],[-a,s.zeros(2)]]).as_explicit())
eta=[1,-1,-1,-1];one=s.eye(4)
for a in range(4):
 for b in range(4):
  assert g[a]*g[b]+g[b]*g[a]==2*eta[a]*one if a==b else g[a]*g[b]+g[b]*g[a]==s.zeros(4)
def slash(v):return sum((eta[i]*v[i]*g[i] for i in range(4)),s.zeros(4))
p=s.Matrix([s.Rational(5,4),-s.Rational(3,4),0,0])
pp=s.Matrix([s.Rational(5,4),s.Rational(3,4),0,0])
q=pp-p;P=pp+p;q2=(q.T*s.diag(*eta)*q)[0]
spins=[s.Matrix([1,0]),s.Matrix([0,1])]
def u(sign,chi):return s.Matrix.vstack(s.Rational(3,2)*chi,sign*s.Rational(1,2)*pauli[0]*chi)
count=0;gordon=0
for x,y in [(s.Rational(1,5),s.Rational(3,10)),(s.Rational(1,4),s.Rational(1,4)),(s.Rational(0),s.Rational(1,3))]:
 z=1-x-y;r=p-x*pp-y*p;rp=pp-x*pp-y*p
 A=2*(z*z+2*z-1)-2*q2*(z+x*y);B=2*z*(1-z);C=2*(2-z)*(y-x)
 for mu in range(4):
  numerator=sum((eta[a]*g[a]*(slash(rp)+one)*g[mu]*(slash(r)+one)*g[a] for a in range(4)),s.zeros(4))
  expected=A*g[mu]+(B*P[mu]+C*q[mu])*one
  for chi in spins:
   for chip in spins:
    left=u(1,chip).conjugate().T*g[0];right=u(-1,chi)
    assert s.simplify((left*(numerator-expected)*right)[0])==0
    count+=1
for mu in range(4):
 isigq=sum((-s.Rational(1,2)*(g[mu]*g[nu]-g[nu]*g[mu])*eta[nu]*q[nu] for nu in range(4)),s.zeros(4))
 for chi in spins:
  for chip in spins:
   assert s.simplify((u(1,chip).conjugate().T*g[0]*(P[mu]*one-2*g[mu]+isigq)*u(-1,chi))[0])==0
   gordon+=1
mp.mp.dps=40
def magnetic(a):
 if a==0:return mp.mpf(1)
 return mp.quad(lambda z:2*z*(1-z)**2/((1-z)**2+z*a*a),[0,mp.mpf('0.5'),mp.mpf('0.99'),1])
values={str(a):str(magnetic(mp.mpf(str(a)))) for a in [0,0.001,1,1000]}
assert abs(magnetic(mp.mpf('.001'))-1)<mp.mpf('.004')
assert magnetic(mp.mpf(1000))<mp.mpf('.000001')
out={'on_shell_numerator_bilinears':count,'Gordon_bilinears':gordon,
 'exact_matrix_result':'PASS','regulated_integral_values':values,
 'scope':'matrix and numerical regression; regulator limits proved by domination in the note'}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out))
