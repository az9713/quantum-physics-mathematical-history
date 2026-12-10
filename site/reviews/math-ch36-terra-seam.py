import numpy as np,itertools
from hashlib import sha256
from pathlib import Path

def P(n,i,j):
 d=2**n; x=np.zeros((d,d),complex)
 for a in range(d):
  bits=[(a>>(n-k-1))&1 for k in range(n)];bits[i],bits[j]=bits[j],bits[i]; b=sum(v<<(n-k-1) for k,v in enumerate(bits));x[b,a]=1
 return x
def chk(q,c,eta):
 n=len(q); I=np.eye(2**n);J=np.eye(2**(n+1)); ps={(i,j):P(n,i,j) for i in range(n) for j in range(i+1,n)}
 def R(i,j,u):return (u*I-1j*eta*c*ps[min(i,j),max(i,j)])/(u+1j*c)
 def tr(z,qs):
  mat=J.copy()
  for j,k in enumerate(qs):mat=((z-k)*J-1j*eta*c*P(n+1,0,j+1))@mat/(z-k+1j*c)
  s=2**n;return mat[:s,:s]+mat[s:,s:]
 errs=[]
 for order in itertools.permutations(q):
  t=tr(.72+.35j,order)
  for j in range(n):
   M=I.copy(); indices=list(range(j+1,n))+list(range(j))
   for i in indices:M=R(j,i,order[j]-order[i])@M
   errs.append(np.linalg.norm(-eta*tr(order[j],order)-M))
  for i in range(n-1):
   Q=(eta*(order[i]-order[i+1])*ps[i,i+1]-1j*c*I)/(order[i]-order[i+1]+1j*c)
   o=list(order);o[i],o[i+1]=o[i+1],o[i]
   errs.append(np.linalg.norm(Q@t-tr(.72+.35j,o)@Q))
 return len(errs),max(errs)
for n in [3,4]:
 for eta in [-1,1]:print('N eta count max residual',n,eta,*chk([-1.4,.1,1.3,2.6][:n],.8,eta))
print('hash',sha256(Path('book/chapters/ch36.html').read_bytes()).hexdigest())

