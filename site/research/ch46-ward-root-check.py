"""Exact off-shell Clifford resolvent check; no loop integral is approximated."""
from pathlib import Path
import sympy as s
from sympy.physics.matrices import mgamma
import json
gamma=[mgamma(i) for i in range(4)]
def slash(p):return sum((gamma[i]*(p[i] if i==0 else -p[i]) for i in range(4)),s.zeros(4))
m=s.Rational(3,2)
p=[s.I*2,s.Rational(1,3),s.Rational(1,4),s.Rational(1,5)]
r=[s.I*3,s.Rational(2,3),s.Rational(-1,4),s.Rational(2,5)]
A=slash(p)-m*s.eye(4);B=slash(r)-m*s.eye(4)
E=A.inv();Ep=B.inv();q=[b-a for a,b in zip(p,r)]
res=Ep*slash(q)*E-(E-Ep)
assert all(s.simplify(v)==0 for v in res)
pc=s.symbols('pc0:4') # covariant components, matching gamma^mu p_mu
numer=sum((gamma[i]*pc[i] for i in range(4)),s.zeros(4))+m*s.eye(4)
den=pc[0]**2-sum(v*v for v in pc[1:])-m*m
explicit=numer/den
subs=dict(zip(pc,[p[0],-p[1],-p[2],-p[3]]))
for mu in range(4):
 # Differentiate the explicit Clifford resolvent independently of the inverse rule.
 deriv=explicit.diff(pc[mu]).subs(subs)
 assert all(s.simplify(v)==0 for v in E*gamma[mu]*E+deriv)
out={'resolvent_component_identities':16,'zero_transfer_inverse_derivative_components':64,
     'result':'PASS','scope':'off-shell matrix identities; loop bounds are analytic in companion proof'}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out))
