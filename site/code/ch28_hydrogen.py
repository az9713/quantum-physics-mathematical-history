import numpy as np
from scipy.integrate import quad
def K(R):
 tot=0
 for l in [0,2]:
  def f(x):return x*x-1/3 if l==0 else -2/3
  def P(x):return 1 if l==0 else (3*x*x-1)/2
  def Q(x):return P(x)*np.log1p(2/(x-1))/2-(1.5*x if l==2 else 0)
  def g(x):return np.exp(-R*x)*f(x)*Q(x)*quad(lambda y:np.exp(-R*y)*f(y)*P(y),1,x,epsabs=1e-13)[0]
  tot+=R**5/(2*l+1)*quad(g,1,np.inf,epsabs=1e-13)[0]
 return tot

def crosscheck(R):
 # Reversing the sign, f2 P2 = -f0 P0. Integrate the common polynomial exactly.
 def primitive(x):return -np.exp(-R*x)*((x*x-1/3)/R+2*x/R**2+2/R**3)
 def transformed(t):
  x=1+t*t
  Q=np.log1p(2/(t*t))/2
  return 2*t*np.exp(-R*x)*((x*x-1/3)*Q+2/15*((3*x*x-1)*Q/2-1.5*x))*(primitive(x)-primitive(1))
 return R**5*quad(transformed,0,np.inf,epsabs=1e-14,epsrel=1e-13)[0]
def evaluate():
 rows=[]
 for R in [1,1.5,2]:
  s=(1+R+R*R/3)*np.exp(-R);k=K(R);d=np.exp(-2*R)*(1/R+5/8-3*R/4-R*R/6);b=s*s/R-2*s*(1+R)*np.exp(-R)+k
  e=abs(k-crosscheck(R)); assert e<2e-10
  rows.append(dict(R=R,overlap=s,K=k,D=d,X=b,singlet=(d+b)/(1+s*s),triplet=(d-b)/(1-s*s),quadrature_difference=e))
 return rows
if __name__=='__main__':print(evaluate())
