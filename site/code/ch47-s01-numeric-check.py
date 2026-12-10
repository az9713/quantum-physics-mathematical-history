import numpy as np, scipy, json, math
from scipy.special import eval_jacobi, gammaln
from scipy.integrate import quad

def radial(s,j,m,x):
 a=abs(m+s);b=abs(m-s);n=round(j-max(abs(m),abs(s)));assert n>=0
 logh=(a+b+1)*math.log(2)-math.log(2*n+a+b+1)+gammaln(n+a+1)+gammaln(n+b+1)-gammaln(n+1)-gammaln(n+a+b+1)
 norm=math.exp(-.5*(math.log(2*math.pi)+logh));h=(1-x)**(a/2)*(1+x)**(b/2);P=eval_jacobi(n,a,b,x);dp=0 if n==0 else .5*(n+a+b+1)*eval_jacobi(n-1,a+1,b+1,x)
 return norm*h*P, norm*h*(dp+P*(-a/(2*(1-x))+b/(2*(1+x))))
checks=[]
for s,j in ((.5,.5),(.5,1.5),(1,2),(-1.5,2.5),(0,2)):
 for m in np.arange(-j,j+1,1):
  norm=2*math.pi*quad(lambda x:radial(s,j,m,x)[0]**2,-1,1,epsabs=1e-11)[0];assert abs(norm-1)<1e-10
  if m<j:
   for x in (-.6,.1,.65):
    f,df=radial(s,j,m,x);gm=radial(s,j,m+1,x)[0];up=-math.sqrt(1-x*x)*df-(m*x+s)/math.sqrt(1-x*x)*f;expected=math.sqrt((j-m)*(j+m+1));assert abs(abs(up)-abs(expected*gm))<1e-10
  checks.append({'s':float(s),'j':float(j),'m':float(m),'norm':norm,'ladder':'pass' if m<j else 'highest'})
with open('book/research/ch47-s01-numeric-results.json','w') as o:json.dump({'cases':checks,'scipy':scipy.__version__,'normalization_tolerance':1e-10,'ladder_tolerance':1e-10,'scope':'finite checks, not proof'},o,indent=2)
print('PASS:',len(checks),'normalizations and interior ladder tests')
