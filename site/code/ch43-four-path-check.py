# Verify all four signed occupation-space paths of source equations (52)-(55).
from collections import defaultdict
from math import sqrt
# (particle occupations; antiparticle occupations), k=0, l=1, n=2,
# i=l+n=3, j=k-n=-2, u=l+n=3, v=k-n=-2.
k,l,n=0,1,2
modes=range(-3,5)
zero=((),())
def act(state, ops):
    a,b=map(dict,state); c=1.0
    for typ, ix in reversed(ops):
        d=a if typ[0]=='a' else b; z=d.get(ix,0)
        if typ[1]=='+': c*=sqrt(z+1);d[ix]=z+1
        elif z: c*=sqrt(z);d[ix]=z-1
        else:return None,0
    return (tuple(sorted((x,y) for x,y in a.items() if y)),tuple(sorted((x,y) for x,y in b.items() if y))),c
def add(out,state,ops,coef):
    t,c=act(state,ops)
    if t is not None:out[t]+=coef*c
def H(state, typ):
    out=defaultdict(float)
    for i in modes:
      for j in modes:
        E=lambda z: 5+z*z
        if typ=='g':
          # symbolic stand-in coefficients with photon selection i-j=n
          v=(2+i+2*j)/sqrt(E(i)*E(j)) if i-j==n else 0
          add(out,state,[('a+',i),('a-',j)],v)
          add(out,state,[('b-',i),('b+',j)],v)
          add(out,state,[('a+',i),('b+',j)],-v)
          add(out,state,[('b-',i),('a-',j)],-v)
        else:
          v=(1+0.03*i+0.02*j)/sqrt(E(i)*E(j)); A=E(i)+E(j); B=E(i)-E(j)
          add(out,state,[('a+',i),('a-',j)],v*A)
          add(out,state,[('b+',j),('b-',i)],-v*A)
          add(out,state,[('a-',j),('b-',i)],v*B)
          add(out,state,[('a+',i),('b+',j)],-v*B)
    return out
E=lambda z:5+z*z
G=lambda i,j:(2+i+2*j)/sqrt(E(i)*E(j)) if i-j==n else 0
S=lambda i,j:(1+0.03*i+0.02*j)/sqrt(E(i)*E(j))
final=(((k,1),),((l,1),))
w=E(k)+E(l)
def state(i,j):return (((i,1),),((j,1),))
cases=[('C1','g','s',k,k-n),('C2','g','s',l+n,l),('C3','s','g',k,l+n),('C4','s','g',k-n,l)]
expect=[S(k-n,l)*(E(k-n)+E(l))*G(k,k-n)/(w-E(k)-E(k-n)), -S(k,l+n)*(E(k)+E(l+n))*G(l+n,l)/(w-E(l+n)-E(l)), G(l+n,l)*S(k,l+n)*(E(k)-E(l+n))/(E(k)+E(l+n)), G(k,k-n)*S(k-n,l)*(E(k-n)-E(l))/(E(k-n)+E(l))]
for (name,first,second,i,j),wanted in zip(cases,expect):
 st=state(i,j); amp=H(zero,first)[st]*H(st,second)[final];den=(w-E(i)-E(j)) if first=='g' else (-E(i)-E(j)); actual=amp/den
 assert abs(actual-wanted)<1e-12,(name,actual,wanted)
 print(name, 'PASS', f'{actual:.12g}')
# A separate on-shell 3D momentum point verifies the four-path sum.
import numpy as np
mass=3.;p=np.array([4.,0.,0.]);r=np.array([0.,4.,0.]);photon=np.array([0.,0.,10.]);k=p;l=-r;i=l+photon;j=k-photon;pol=np.array([1.,0.,0.])
Ev=lambda v:sqrt(mass**2+v@v)
Sv=lambda a,b:1/(2*sqrt(Ev(a)*Ev(b)))
Gv=lambda a,b:pol@(a+b)/(2*sqrt(Ev(a)*Ev(b)))
w=Ev(k)+Ev(l)
assert abs(w-np.linalg.norm(photon))<1e-12
paths=(Sv(j,l)*(Ev(j)+Ev(l))*Gv(k,j)/(w-Ev(k)-Ev(j))-Sv(k,i)*(Ev(k)+Ev(i))*Gv(i,l)/(w-Ev(i)-Ev(l))+Gv(i,l)*Sv(k,i)*(Ev(k)-Ev(i))/(Ev(k)+Ev(i))+Gv(k,j)*Sv(j,l)*(Ev(j)-Ev(l))/(Ev(j)+Ev(l)))
vec=Ev(l)*p/(Ev(k)-p[2])+Ev(k)*r/(Ev(l)-r[2]);closed=-(pol@vec)/(w*sqrt(Ev(k)*Ev(l)))
assert abs(paths-closed)<1e-12
print('on-shell four-path sum PASS', paths,closed)
