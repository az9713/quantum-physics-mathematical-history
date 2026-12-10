"""Author-side exact checks, not the different-model independent review."""
from pathlib import Path
import json
import sympy as S

B=Path(__file__).resolve().parents[1]
checks=0
def eq(a,b):
 global checks
 assert S.simplify(a-b)==0,(a,b)
 checks+=1
n,u=S.symbols('n u',real=True)
M=20
a=S.zeros(M)
for j in range(1,M):a[j-1,j]=S.sqrt(j)
Q=a+a.T;Q4=Q**4;X=Q/S.sqrt(2);P=S.I*(a.T-a)/S.sqrt(2)
for j in range(10):
 eq((X*P-P*X)[j,j],S.I)
 eq(Q4[j,j],6*j*j+6*j+3)
 eq(Q4[j+2,j],(4*j+6)*S.sqrt((j+1)*(j+2)))
 eq(Q4[j+4,j],S.sqrt((j+1)*(j+2)*(j+3)*(j+4)))
 e2=sum(Q4[k,j]**2/(256*(j-k))for k in range(M)if k!=j)
 eq(e2,-S.Rational(1,128)*(34*j**3+51*j*j+59*j+21))
 # Independently form first-order eigenvector corrections and coordinate amplitudes.
 def corr(j):return S.Matrix([Q4[k,j]/(16*(j-k))if k!=j else 0 for k in range(M)])
 if j>=1:
  dx=(corr(j).T*X[:,j-1])[0]+(X[j,:]*corr(j-1))[0]
  eq(dx,-3*j*S.sqrt(S.Rational(j,2))/8)
 if j>=3:
  dx3=(corr(j).T*X[:,j-3])[0]+(X[j,:]*corr(j-3))[0]
  eq(dx3,S.sqrt(j*(j-1)*(j-2))/(16*S.sqrt(2)))
 if j>=5:
  dx5=(corr(j).T*X[:,j-5])[0]+(X[j,:]*corr(j-5))[0]
  eq(dx5,0)
D=lambda n:n*(n+S.Rational(1,2))
A2=lambda n,u:(n+u+1)*(n-u)/D(n)
B2=lambda n,u:(n+u+1)*(n+u)/(4*D(n))
C2=lambda n,u:(n-u)*(n-u+1)/(4*D(n))
norm=(A2(n,u)/2+B2(n,u)+C2(n,u+1)+A2(n+1,u)/2+C2(n+1,u)+B2(n+1,u+1))/2
eq(norm,(2*n+3)/(2*(n+1)))
eq(norm.subs({n:2,u:0}),S.Rational(7,6))
eq(B2(n,u)-C2(n,u),u/n)
eq(A2(n,u)*A2(n-1,u)/4,4*C2(n,u+1)*B2(n-1,u+1))
poly=34*n**3+51*n*n+59*n+21
eq(poly-poly.subs(n,n-1),6*(17*n*n+7))
t,T,d=S.symbols('t T d',positive=True)
# Check the third-harmonic three placements explicitly in units s^5 F_n / omega^2.
eq((2*n-5)/8-3*n/4-3*(n-1)/4+(n-3)/8+(n+1)/8-3*(n-2)/4+(2*n+1)/8,-3*(n-1)/2)
out={'status':'pass','exact_assertions':checks,'scope':'Finite harmonic paths, formal quartic coefficients/amplitudes and literal original rotator algebra; author-side only','independent_review':'See separately commissioned different-model review, not this file.'}
(B/'research'/'ch11-author-math.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out))
