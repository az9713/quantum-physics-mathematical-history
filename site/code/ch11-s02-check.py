import numpy as np
from scipy.integrate import quad
# Single a=b=1 scalar term, d_a=d_b=I, Omega=I, at I=2.
# Direct Poisson bracket kernel is -u I^2 exp(-i I u), with observation phase factored out.
I=2.; z=0.3+0.7j
f=lambda u:-u*I**2*np.exp(1j*(z-I)*u)
value=quad(lambda x:f(x).real,0,np.inf,epsabs=1e-10)[0]+1j*quad(lambda x:f(x).imag,0,np.inf,epsabs=1e-10)[0]
expected=I**2/(z-I)**2
print('numerical',value,'analytic',expected,'absolute_error',abs(value-expected))
assert abs(value-expected)<1e-8
# Independent finite-matrix check of the two-creation route and sqrt(2) factor.
import numpy as np
E=np.array([0.,1.2,2.9]); wa=.4; wb=.8
Da=np.array([[0.,.3,.7],[.3,0.,.5],[.7,.5,0.]])
Db=np.array([[0.,.6,-.2],[.6,0.,.4],[-.2,.4,0.]])
P,Q=1,0
# General nonresonant coefficient; photon-energy matching is not needed for this algebra.
exact=0.
for r in range(3):
 exact+=np.sqrt(2)*(Db[Q,r]*Da[r,P]/(E[P]-E[r]-wa)+Da[Q,r]*Db[r,P]/(E[P]-E[r]-wb))
N=3
a=np.zeros((N,N));a[0,1]=1;a[1,2]=np.sqrt(2)
I=np.eye(N); H=np.kron(np.diag(E),np.kron(I,I))+np.kron(np.eye(3),np.kron(np.diag(np.arange(N))*wa,I))+np.kron(np.eye(3),np.kron(I,np.diag(np.arange(N))*wb))
V=np.kron(Da,np.kron(a+a.T,I))+np.kron(Db,np.kron(I,a+a.T))
idx=lambda atom,na,nb:atom*N*N+na*N+nb
initial=idx(P,1,0); final=idx(Q,2,1); gaps=H[initial,initial]-np.diag(H); numerical=sum(V[final,j]*V[j,initial]/gaps[j] for j in range(len(gaps)) if abs(V[final,j]*V[j,initial])>1e-14)
print('two-creation coefficient',numerical,'analytic',exact,'abs_error',abs(numerical-exact));assert abs(numerical-exact)<1e-12
# Exact rational recurrence checks for source 1925 examples.
from fractions import Fraction
F=Fraction(0)
for n in range(10):
 F=Fraction(n+1,n+3)*(3+F); assert F==n+1
G=Fraction(0)
for m in range(1,11):
 G=Fraction(m,m+1)*(2+G); assert G==m
print('Reiche–Thomas oscillator/rotator recurrence checks: exact for first 10 steps')
# Recheck the angle-averaged tensor against S01.6, including both Fourier signs.
I=2.;z=.3+.7j
unaveraged=sum(-2*a*I/(z-a*I)-I**2/(z-a*I)**2 for a in (-1,1))
s01=sum(a*(2*I/(a*I-z)-a*I**2/(a*I-z)**2) for a in (-1,1))
print('angle-averaged classical kernel discrepancy',abs(unaveraged-s01));assert abs(unaveraged-s01)<1e-12
# Complex polarization comparison under the explicit source-to-matrix phase assignments.
rng=np.random.default_rng(171925)
D=[]
for k in range(3):
 a=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3));D.append((a+a.conj().T)/2)
D=np.asarray(D); ea=rng.normal(size=3)+1j*rng.normal(size=3);eb=rng.normal(size=3)+1j*rng.normal(size=3)
P,Q,R=0,1,2; En=np.array([0.,1.,3.]); freq=.7; h=1.;np_=En[R]-En[P];nq=En[Q]-En[R];nu0=En[Q]-En[P]
Ap=np.conj(D[:,P,R]);Aq=np.conj(D[:,R,Q]);Es=ea.conj()
orig=(Aq*np.dot(Es,Ap)/(np_+freq)-Ap*np.dot(Es,Aq)/(nq+freq))/4
out=np.dot(eb.conj(),orig.conj())
Dain=np.einsum('j,jkl->kl',ea,D);Dbout=np.einsum('j,jkl->kl',eb.conj(),D)
modern=Dbout[P,R]*Dain[R,Q]/(En[Q]+freq-En[R])+Dain[P,R]*Dbout[R,Q]/(En[Q]-(freq+nu0)-En[R])
print('complex positive-branch identity error',abs(modern+4*out));assert abs(modern+4*out)<1e-12
# Negative-output branch uses P=excited, Q=ground and a distinct intermediate.
P,Q,R=1,0,2;En=np.array([0.,1.2,2.9]);freq=.4;nu0=En[Q]-En[P];wout=-freq-nu0;np_=En[R]-En[P];nq=En[Q]-En[R]
Ap=D[:,R,P];Aq=D[:,Q,R];Es=ea.conj();orig=(Aq*np.dot(Es,Ap)/(np_+freq)-Ap*np.dot(Es,Aq)/(nq+freq))/4
out=np.dot(eb.conj(),orig);Daout=np.einsum('j,jkl->kl',ea.conj(),D)
modern=np.sqrt(2)*(Dbout[Q,R]*Daout[R,P]/(En[P]-En[R]-freq)+Daout[Q,R]*Dbout[R,P]/(En[P]-En[R]-wout))
print('complex negative-branch identity error',abs(modern+4*np.sqrt(2)*out));assert abs(modern+4*np.sqrt(2)*out)<1e-12
