import numpy as np
from scipy.optimize import root, brentq
from scipy.integrate import quad
from itertools import product
from hashlib import sha256
from pathlib import Path

def swap(n,i,j):
 P=np.zeros((2**n,2**n),complex)
 for a in product(range(2),repeat=n):
  b=list(a); b[i],b[j]=b[j],b[i]
  ix=lambda x:sum(v*2**(n-1-k) for k,v in enumerate(x))
  P[ix(b),ix(a)]=1
 return P
I=np.eye(8); p12,p13,p23=swap(3,0,1),swap(3,0,2),swap(3,1,2)
errs=[]
for a,b,z in [(1.3,-.7,1.2j),(.2+1j,1.7-.4j,.9j),(-2,3,-.6j)]:
 A=a*I+z*p12; B=(a+b)*I+z*p13; C=b*I+z*p23
 errs.append(np.linalg.norm(A@B@C-C@B@A))
for c in [.5,4,20,100]:
 x=brentq(lambda x: x*np.tan(x)-c/4,1e-12,np.pi/2-1e-9)
 norm=.5+np.sin(2*x)/(4*x)
 f=lambda t:np.cos(x*(2*t-1))**2/norm
 assert abs(quad(f,0,1)[0]-1)<1e-11
 print('pair cL,x,contact,energy',c,x,f(0),(2*x/np.pi)**2)
for n in [4,12,48]:
 c=2.; L=float(n); q=2*np.pi*(np.arange(n)-(n-1)/2)/L
 def eq(k):return L*k+2*np.arctan((k[:,None]-k[None,:])/c).sum(axis=1)-L*q
 sol=root(eq,q,tol=1e-11); assert sol.success or np.linalg.norm(eq(sol.x))<1e-9
 print('roots N, range, energy, residual',n, sol.x[0], sol.x[-1],np.sum(sol.x**2)/L,np.max(abs(eq(sol.x))))
print('YBE maximum matrix residual',max(errs))
print('chapter sha256',sha256(Path('book/chapters/ch36.html').read_bytes()).hexdigest())
