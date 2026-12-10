import sympy as S
D,s,m,A,B=S.symbols('D s m A B', nonzero=True)
a=(A/2+(m-s/4)*B)/(D-1)
b=((D-2)*A/(2*s)+(D/S.Integer(4)-m/s)*B)/(D-1)
assert S.simplify(D*a+s*b-A-m*B)==0
assert S.simplify(s*a+s*s*b-s*A/2-s*s*B/4)==0
# EU background contractions: N=3, kinetic and mass shifts, six-field coefficients
N=S.symbols('N'); assert S.simplify(-S.Rational(1,2)+(N+2)/S.Integer(4)-S.Rational(3,4)) .subs(N,3)==0
assert S.simplify(-S.Rational(1,2)+3*(N+4)/S.Integer(16)).subs(N,3)==S.Rational(13,16)
print('PASS massive tensor trace / double contraction and N=3 background tadpole coefficients')
# Massive crossed-bubble algebra; m denotes M^2.
e=S.symbols('e');t=S.symbols('t');d=4-2*e
ca=(4*d*m-d*s-2*t)/(2*(d-1))
cb=(4*d*m**2-4*d*m*s+d*s**2+12*m**2-4*m*s-8*m*t+2*s*t)/(4*(d-1))
assert S.simplify(S.diff(ca,e).subs(e,0)-(4*m-s-2*t)/9)==0
assert S.simplify(S.diff(cb,e).subs(e,0)-(s-4*m)*(s-4*m+2*t)/18)==0
u=4*m-s-t
f=lambda x,y:m*(4*m-x-2*y)/9+(x-4*m)*(x-4*m+2*y)/18
assert S.simplify(f(t,s)+f(u,s)-((4*m*m-3*m*s)/9+(t*t+u*u-2*s*s)/18))==0
print('PASS exact-dimensional crossed-bubble expansion and finite pole products')
K=(s*s-m*m)/2 + ((14*m*m-10*m*t-4*m*s+2*t*t+t*s)+(14*m*m-10*m*u-4*m*s+2*u*u+u*s))/6 + m*(-s+S.Rational(7,6)*m)
assert S.simplify(K-((s-2*m)**2+(t-2*m)**2+(u-2*m)**2)/3)==0
print('PASS massive bubble + tadpole + external-leg UV polynomial')
x=S.symbols('x');u=4*x-s-t
K=((s-2*x)**2+(t-2*x)**2+(u-2*x)**2)/3
# scale derivatives times 16pi^2
beta=(-S.Rational(1,3),-S.Rational(2,3),S.Rational(1,2),-2)
local=2*beta[0]*(s-2*x)**2+beta[1]*((t-2*x)**2+(u-2*x)**2)+2*beta[2]*x*x+2*beta[3]*x*(s-x)
assert S.simplify(local+2*(K+2*x*s-S.Rational(5,2)*x*x))==0
ours=-8*x*x/9+2*x*s/3+(t*t+u*u-2*s*s)/18
later=(53*x*x-24*x*s-8*s*s-5*(t*t+u*u))/18
assert S.simplify(later-ours+K+2*x*s-S.Rational(5,2)*x*x)==0
print('PASS physical-parameter scale cancellation and finite scheme translation')
# Compare full candidate local polynomial to explicit independent barred-coupling expression.
l1,l2,l3,l4,L=S.symbols('l1 l2 l3 l4 L')
cts=2*l1*(s-2*x)**2+l2*((t-2*x)**2+(u-2*x)**2)+2*l3*x*x+2*l4*x*(s-x)
pol=-8*x*x/9+2*x*s/3+(t*t+u*u-2*s*s)/18-(K+2*x*s-S.Rational(5,2)*x*x)*L
# Here scaled li denote 16 pi^2 l_i^r; li=gamma_i/2*(barli+L-1).
bar=S.symbols('b1:5');gam=(S.Rational(1,3),S.Rational(2,3),-S.Rational(1,2),S.Integer(2))
conv=dict(zip((l1,l2,l3,l4),[g*(b+L-1)/2 for g,b in zip(gam,bar)]))
later=(2*bar[0]*(s-2*x)**2+2*bar[1]*(-8*x*x+4*x*s+t*t+u*u)+(53*x*x-24*x*s-8*s*s-5*(t*t+u*u))/3)/6+x*(4*s*bar[3]-x*(bar[2]+4*bar[3]))/2
assert S.simplify((cts+pol).subs(conv)-later)==0
print('PASS full finite source-polynomial and barred-coupling crosswalk')
# Direct flavour sum of both massive four-pion vertices, before integration.
D0,D1,a,b=S.symbols('D0 D1 a b');v=s-m
L=(D0+m+2*a,D1+m-s-2*a);R=(D0+m-2*b,D1+m-s+2*b)
delta=lambda a,b:int(a==b)
def flavour(A,B,C,E):
 out=0
 for i in range(3):
  for j in range(3):
   lv=v*delta(A,B)*delta(i,j)+L[0]*delta(A,i)*delta(B,j)+L[1]*delta(A,j)*delta(B,i)
   rv=v*delta(C,E)*delta(i,j)+R[0]*delta(C,i)*delta(E,j)+R[1]*delta(C,j)*delta(E,i)
   out+=lv*rv
 return S.expand(out)
assert S.simplify(flavour(0,0,1,1)-(3*v*v+v*(sum(L)+sum(R))))==0
assert S.simplify(flavour(0,1,0,1)-(L[0]*R[0]+L[1]*R[1]))==0
print('PASS direct massive 1122 and 1212 flavour-index contractions')
import mpmath as mp
for r in (mp.mpf('0.01'),mp.mpf('0.2'),mp.mpf('0.8'),mp.mpf('0.999')):
 integral=-mp.quad(lambda z:mp.log(1-r+r*z*z),[0,1])
 closed=2-2*mp.sqrt((1-r)/r)*mp.atan(mp.sqrt(r/(1-r)))
 assert abs(integral-closed)<mp.mpf('1e-12')
print('PASS massive bubble integral against elementary closed form')
# Threshold coefficients; li stand for 16*pi**2*l_i^r.
L=S.symbols("L")
def threshold_amplitude(ss,tt,uu):
    coupling=2*l1*(ss-2*x)**2+l2*((tt-2*x)**2+(uu-2*x)**2)+2*l3*x*x+2*l4*x*(ss-x)
    k=((ss-2*x)**2+(tt-2*x)**2+(uu-2*x)**2)/3
    polynomial=-8*x*x/9+2*x*ss/3+(tt*tt+uu*uu-2*ss*ss)/18-(k+2*x*ss-S.Rational(5,2)*x*x)*L
    cs=(ss*ss-x*x)/2
    ct=(14*x*x+tt*(ss+2*tt)-2*x*(2*ss+5*tt))/6
    cu=(14*x*x+uu*(ss+2*uu)-2*x*(2*ss+5*uu))/6
    cut=2*sum(c for channel,c in ((ss,cs),(tt,ct),(uu,cu)) if channel==4*x)
    return S.expand(coupling+polynomial+cut)
AA=threshold_amplitude(4*x,0,0)
AB=threshold_amplitude(0,4*x,0)
assert S.simplify(3*AA+2*AB-x*x*(2*(20*l1+20*l2+5*l3+7*l4)+49-S.Rational(63,2)*L))==0
assert S.simplify(2*AB-x*x*(4*(4*l1+4*l2+l3-l4)+4-3*L))==0
print('PASS both physical-mass threshold polynomials')
# Chiral-limit reconstruction: Jbar(x) -> (2+ln(m/mu^2)-ln(-x/mu^2))/(16*pi^2).
ss,tt,uu=S.symbols('ss tt uu'); uu=-ss-tt
K0=(ss*ss+tt*tt+uu*uu)/3
P0=(tt*tt+uu*uu-2*ss*ss)/18
assert S.simplify(2*K0+P0-(S.Rational(5,9)*ss*ss+S.Rational(13,18)*(tt*tt+uu*uu)))==0
print('PASS massive formula reduces to independently reviewed massless finite polynomial')
# Threshold coefficients translated into the scale-independent barred convention.
L=S.symbols('L');b1,b2,b3,b4=bar
scaled=[g*(b+L-1)/2 for g,b in zip(gam,bar)]
q0=S.expand(2*(20*scaled[0]+20*scaled[1]+5*scaled[2]+7*scaled[3])+49-S.Rational(63,2)*L)
q2=S.expand(4*(4*scaled[0]+4*scaled[1]+scaled[2]-scaled[3])+4-3*L)
assert S.simplify(q0-(S.Rational(20,3)*b1+S.Rational(40,3)*b2-S.Rational(5,2)*b3+14*b4+S.Rational(35,2)))==0
assert S.simplify(q2-(S.Rational(8,3)*b1+S.Rational(16,3)*b2-b3-4*b4+1))==0
print('PASS threshold barred-coupling coefficients and cancellation of scale logs')
# Compare physical mass/decay-constant shifts to barred-coupling forms.
assert S.simplify(2*scaled[2]-(1-L)/2+b3/2)==0
assert S.simplify(scaled[3]+1-L-b4)==0
print('PASS mass and decay-constant barred-coupling conversion')
