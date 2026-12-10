"""Exact paired-operator check and independent proper-time quadratures."""
from pathlib import Path
import sympy as s,mpmath as mp,json
I=s.I
sig=[s.Matrix([[0,1],[1,0]]),s.Matrix([[0,-I],[I,0]]),s.diag(1,-1)]
gm=[s.diag(1,1,-1,-1)]
for a in sig:gm.append(s.BlockMatrix([[s.zeros(2),a],[-a,s.zeros(2)]]).as_explicit())
ge=[gm[0]]+[I*a for a in gm[1:]]
g5=ge[0]*ge[1]*ge[2]*ge[3];assert g5*g5==s.eye(4) and g5.H==g5
dd=[I*s.diag(2,-1),s.Matrix([[0,1],[-1,0]]),s.zeros(2),s.zeros(2)]
aa=[s.diag(1,2),s.Matrix([[0,1],[1,0]]),s.zeros(2),s.zeros(2)]
sigma=s.diag(2,3);pi=s.diag(1,-s.Rational(1,2))
kin=sum((s.kronecker_product(ge[i],dd[i]) for i in range(4)),s.zeros(8))
axial=sum((s.kronecker_product(ge[i]*g5,aa[i]) for i in range(4)),s.zeros(8))
scalar=s.kronecker_product(s.eye(4),sigma);pseudo=I*s.kronecker_product(g5,pi)
dp=kin-I*axial/3+scalar+pseudo;dm=kin+I*axial/3+scalar-pseudo
chiral=s.kronecker_product(g5,s.eye(2));assert dm==chiral*dp.H*chiral
pair=s.simplify(dp.det()*dm.det());positive=s.simplify(dp.det()*s.conjugate(dp.det()))
assert s.simplify(pair-positive)==0 and s.im(pair)==0 and pair>0
mp.mp.dps=40;checks=[]
for cutoff in [2,10,100]:
 z=mp.mpf(1)/(cutoff**2)
 i1q=mp.quad(lambda u:mp.exp(-u)/(u*u),[z,1,mp.inf])/(16*mp.pi**2)
 i1=(cutoff**2*mp.exp(-z)-mp.e1(z))/(16*mp.pi**2)
 assert abs(i1q-i1)<mp.mpf('1e-30')
 remainder=mp.e1(z)-mp.log(1/z)+mp.euler
 assert 0<=remainder<=z
 checks.append({'Lambda_over_M':cutoff,'gLambda2_tuned':str(cutoff**2/(4*i1)),'E1_remainder':str(remainder)})
out={'nonconstant_two_mode_operator_adjoint_relation':'PASS','paired_determinant_positive':'PASS',
 'proper_time_quadratures_and_remainder_bounds':checks,
 'scope':'finite matrix and numerical regressions of the analytic proofs; no continuum existence claim'}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
