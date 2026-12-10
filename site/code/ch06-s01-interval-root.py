"""Interval Krawczyk inclusion for the asymmetric Bohr root."""
import json
import mpmath as mp
mp.mp.dps=70
mp.iv.dps=60
c=[mp.mpf('1.44610477775929332905183495250363938659666601'),mp.mpf('0.136789188162439087114858778517310498557609896')]
radius=mp.mpf('1e-25')
def f(u,v):return mp.matrix([3*u/(1+u*u)**mp.mpf('1.5')-2/(u+v)**2,3*v/(1+v*v)**mp.mpf('1.5')-1/(u+v)**2])
def jac(u,v):
 d=(u+v)**3
 return mp.matrix([[3*(1-2*u*u)/(1+u*u)**mp.mpf('2.5')+4/d,4/d],[2/d,3*(1-2*v*v)/(1+v*v)**mp.mpf('2.5')+2/d]])
Y=jac(*c)**-1
iv=mp.iv
def I(x):return iv.mpf(str(x))
X=[iv.mpf([str(x-radius),str(x+radius)]) for x in c]
u,v=X;d=(u+v)**3
J=[[3*(1-2*u*u)/(1+u*u)**iv.mpf('2.5')+4/d,4/d],[2/d,3*(1-2*v*v)/(1+v*v)**iv.mpf('2.5')+2/d]]
# Evaluate f at the centre with interval arithmetic, not rounded point arithmetic.
u0,v0=map(I,c)
F=[3*u0/(1+u0*u0)**iv.mpf('1.5')-2/(u0+v0)**2,3*v0/(1+v0*v0)**iv.mpf('1.5')-1/(u0+v0)**2]
YI=[[I(Y[i,j]) for j in range(2)] for i in range(2)]
err=[iv.mpf([str(-radius),str(radius)]) for _ in range(2)]
K=[]
norm_bound=mp.mpf('0')
for i in range(2):
 k=I(c[i])-sum(YI[i][j]*F[j] for j in range(2))
 row=mp.mpf('0')
 for j in range(2):
  entry=I(int(i==j))-sum(YI[i][l]*J[l][j] for l in range(2))
  row+=max(abs(mp.mpf(entry.a)),abs(mp.mpf(entry.b)))
  k+=entry*err[j]
 norm_bound=max(norm_bound,row)
 K.append(k)
 assert k.a>X[i].a and k.b<X[i].b,(i,k,X[i])
assert norm_bound<1
out={'center':[str(x) for x in c],'radius':str(radius),'krawczyk':[str(x) for x in K],'strict_inclusion':True,'contraction_row_bound':str(norm_bound),'interpretation':'existence and uniqueness in this box by interval inclusion and contraction; no global uniqueness'}
open('book/research/ch06-s01-interval-root-results.json','w',encoding='utf-8').write(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
