"""Independent integer certificate. q=sqrt(x), u=y, v=dy/dx.
u_q=2qv, v_q=2u^(3/2); no truncation at the singular origin.
On 0<=q<=2, .1<=u<=2, |v|<=2, first derivatives bounded by 8, 6.
u'''=8u^1.5+12q^2 sqrt(u)v, v'''=6sqrt(u)v+6q^2 v²/sqrt(u)+12q u².
Each absolute value <600, Taylor step error <=100 h³.
"""
from math import isqrt
from pathlib import Path
import json
S=10**24;N=50000;D=N**3*S;err=100*S//N**3+1
def shot(n,limit):
 a=b=S;c=d=-n*S//100
 for i in range(limit):
  assert i<2*N and S//10+8*S//N<a<=b<2*S-8*S//N and -2*S+6*S//N<c<=d<2*S-6*S//N
  l=isqrt(a*S);u=isqrt(b*S)+1
  # Endpoints are integers in units of S^-1. Floor lower and ceil upper.
  low=min(l*c,u*c);high=max(l*d,u*d)
  a,b,c,d=(a+((2*i+1)*c*N*S+2*i*a*l)//D-err,
           b-(-((2*i+1)*d*N*S+2*i*b*u)//D)+err,
           c+(2*N*N*a*l+3*i*low)//D-err,
           d-(-(2*N*N*b*u+3*i*high)//D)+err)
 if n==158:assert c>0
 else:
  assert d<0 and d*d*limit*S>2*N*b*b*(isqrt(b*S)+1)
 return dict(slope_hundredths=n,q_numerator=limit,y=[a,b],v=[c,d])
res=dict(step_denominator=N,scale=S,shots=[shot(158,90000),shot(160,71000)])
print(res)
(Path(__file__).resolve().parents[1]/'research/ch27-review-integer.json').write_text(json.dumps(res,indent=2))
