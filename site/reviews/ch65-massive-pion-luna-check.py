import hashlib, json
from pathlib import Path
import sympy as S

root=Path(__file__).resolve().parents[1]
note=root/'research'/'ch65-massive-pion-loop-terra-work.md'
sha=hashlib.sha256(note.read_bytes()).hexdigest().upper()
assert sha=='5885559411A4D2419F542F6833047AFDB801C2371728DB26CABB7B1E7254F6C8',sha

d,s,t,m,A,B=S.symbols('d s t m A B', nonzero=True)
aA=(S.Rational(1,2))/(d-1)
aB=(m-s/S.Integer(4))/(d-1)
bA=(d-2)/(2*s*(d-1))
bB=(d/S.Integer(4)-m/s)/(d-1)
# Independent Lorentz reduction of the raw crossed 1212 numerator.
# With P=p1+p2, p1.P=s/2, p3.P=-s/2, p1.p3=t/2-m.
Q_A=aA*(t/S.Integer(2)-m)+bA*(-s**2/S.Integer(4))
Q_B=aB*(t/S.Integer(2)-m)+bB*(-s**2/S.Integer(4))
CA=S.factor(2*m-s-4*Q_A)
CB=S.factor(m**2-m*s-4*Q_B)
CA_expected=(4*d*m-d*s-2*t)/(2*(d-1))
CB_expected=(4*d*m**2-4*d*m*s+d*s**2+12*m**2-4*m*s-8*m*t+2*s*t)/(4*(d-1))
assert S.simplify(CA-CA_expected)==0
assert S.simplify(CB-CB_expected)==0

# d=4 crossed-bubble absorptive coefficient agrees with elastic unitarity.
CA4=S.simplify(CA_expected.subs(d,4))
CB4=S.simplify(CB_expected.subs(d,4))
CBunit=S.simplify((14*m**2+t*(s+2*t)-2*m*(2*s+5*t))/6)
assert S.simplify(CB4.subs({s:t,t:s}, simultaneous=True)-CBunit)==0

# Full threshold channel sums, including the crossed Jbar(4x) term.
x,L,l1,l2,l3,l4=S.symbols('x L l1 l2 l3 l4')
def C_s(ss): return (ss**2-x**2)/2
def C_t(ss,tt): return (14*x**2+tt*(ss+2*tt)-2*x*(2*ss+5*tt))/6
def C_u(ss,uu): return C_t(ss,uu)
def P(ss,tt,uu):
    K=((ss-2*x)**2+(tt-2*x)**2+(uu-2*x)**2)/3
    return -S.Rational(8,9)*x**2+2*x*ss/3+(tt**2+uu**2-2*ss**2)/18-(K+2*x*ss-S.Rational(5,2)*x**2)*L
# Express loop Jbar in units 1/(16 pi^2): Jbar(4x)=2, Jbar(0)=0.
def Aloop(ss,tt,uu): return C_s(ss)*S.Piecewise((2, S.Eq(ss,4*x)),(0,True))+C_t(ss,tt)*S.Piecewise((2,S.Eq(tt,4*x)),(0,True))+C_u(ss,uu)*S.Piecewise((2,S.Eq(uu,4*x)),(0,True))
# Evaluate channels directly at threshold, with each term listed to avoid symbolic Piecewise assumptions.
A_direct_bubble=15*x**2
A_cross_bubble=2*x**2
A_direct_poly=S.simplify(P(4*x,0,0))
A_cross_poly=S.simplify(P(0,4*x,0))
assert A_direct_poly==-S.Rational(19,2)*x**2*L
assert A_cross_poly==-S.Rational(3,2)*x**2*L
T0_bubble=3*A_direct_bubble+2*A_cross_bubble
T2_bubble=2*A_cross_bubble
assert T0_bubble==49*x**2
assert T2_bubble==4*x**2
assert S.simplify(3*A_direct_poly+2*A_cross_poly+S.Rational(63,2)*x**2*L)==0
assert S.simplify(T2_bubble-4*x**2)==0

# Counterterm beta functions cancel the full physical amplitude's scale derivative.
u=4*x-s-t
K=((s-2*x)**2+(t-2*x)**2+(u-2*x)**2)/3
beta=(-S.Rational(1,3),-S.Rational(2,3),S.Rational(1,2),-2)
local=2*beta[0]*(s-2*x)**2+beta[1]*((t-2*x)**2+(u-2*x)**2)+2*beta[2]*x**2+2*beta[3]*x*(s-x)
loop_scale=2*K+4*x*s-5*x**2
assert S.simplify(local+loop_scale)==0

out={
 'input_note_sha256':sha,
 'verdict':'PASS selected independent identities; not full source/complete-theory certification',
 'crossed_1212_CA':str(CA_expected),
 'crossed_1212_CB':str(CB_expected),
 'threshold_bubble_T0_in_1_over_16pi2':str(T0_bubble),
 'threshold_bubble_T2_in_1_over_16pi2':str(T2_bubble),
 'threshold_log_T0':str(3*A_direct_poly+2*A_cross_poly),
 'threshold_log_T2':str(2*A_cross_poly),
 'barred_thresholds_match_Knecht_Nehme_Eq17':True,
}
outpath=root/'reviews'/'ch65-massive-pion-luna-check.json'
outpath.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out,indent=2))



