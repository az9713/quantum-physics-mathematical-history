"""Independent checks for the C62-S01 scalar/quartic one-loop specialization."""
from fractions import Fraction as F
import json
import math
from pathlib import Path
import hashlib
import re

root=Path(__file__).resolve().parents[2]
chapter=root/"book"/"chapters"/"ch62-s01.html"

def coeffs(N,nf):
    cf=F(N*N-1,2*N)
    K=F(N-1,2)+F((N-1)**2,N*N)
    b0=F(11*N,3)-F(2*nf,3)-F(1,6)
    A=4*(N+4)
    B=2*b0-12*cf
    C=F(3,2)*K
    return cf,K,b0,F(A),B,C

for N in (2,3,6):
    cf,K,b0,A,B,C=coeffs(N,0)
    K_spectrum=F(2*(N-1),4)+F((N-1)**2,N*N)
    assert K==K_spectrum
assert coeffs(2,0)[1]==F(3,4)
assert coeffs(2,0)[5]==F(9,8)
assert F(1,3)/F(4,3)==F(1,4)
assert F(1,6)/F(4,3)==F(1,8)
# Exact antiderivatives used in the loop pole extraction.
assert F(1,1) - 4*F(1,2) + 4*F(1,3) == F(1,3)
assert 8*(F(1,2)-F(1,3)) == F(4,3)
# Landau transverse-projector angular factor in d=4.
assert 4*(1-F(1,4)) == 3

cf,K,b0,A,B,C=coeffs(6,31)
disc=B*B-4*A*C
# Exact square root of the rational discriminant in this selected integer example.
assert disc==F(2704,9)
sqrt_disc=F(52,3)
root_minus=(-B-sqrt_disc)/(2*A)
root_plus=(-B+sqrt_disc)/(2*A)
assert (cf,K,b0,A,B,C)==(F(35,12),F(115,36),F(7,6),F(40),F(-98,3),F(115,24))
assert (root_minus,root_plus)==(F(23,120),F(5,8))
assert A>0 and C>0 and B<0 and disc>0 and b0>0

A0=float(A); B0=float(B); C0=float(C)
rm=float(root_minus); rp=float(root_plus)
def P(x): return A0*x*x+B0*x+C0
assert P(0.0)>0 and P((rm+rp)/2)<0 and P(rp+0.1)>0

def rk4(x0, h=1e-4, stop=20.0, blow=1e4):
    x=x0; s=0.0
    while s<stop and abs(x)<blow:
        k1=P(x); k2=P(x+h*k1/2); k3=P(x+h*k2/2); k4=P(x+h*k3)
        x += h*(k1+2*k2+2*k3+k4)/6
        s += h
    return x,s
traj_low=rk4(0.1)
traj_mid=rk4(0.4)
assert abs(traj_low[0]-rm)<1e-7
assert abs(traj_mid[0]-rm)<1e-7
# The exact upper root is stationary; its derivative vanishes algebraically.
assert B*root_plus*2 + 2*A*root_plus*root_plus + 2*C == 0 # 2*P(root_plus)=0
assert rp>0 and rm>0

svg_path=root/"book"/"research"/"ch62-s01-flow.svg"
svg=svg_path.read_text(encoding="utf-8")
arrows=[(float(a),float(b)) for a,b in re.findall(
    r'<path d="M([\d.]+) [\d.]+ L([\d.]+) [\d.]+".*?marker-end="url\(#arrow\)"',svg)]
x_lower=80+650*rm/0.9
x_upper=80+650*rp/0.9
assert len(arrows)==3
assert 80<arrows[0][0]<arrows[0][1]<x_lower
assert x_lower<arrows[1][1]<arrows[1][0]<x_upper
assert x_upper<arrows[2][0]<arrows[2][1]<730

out={
 "chapter_sha256":hashlib.sha256(chapter.read_bytes()).hexdigest(),
 "checks":{
  "scalar_to_Dirac_screening_complex":str(F(1,3)/F(4,3)),
  "scalar_to_Dirac_screening_real":str(F(1,6)/F(4,3)),
  "fundamental_mass_trace_matches_spectrum_for_N":[2,3,6],
  "SU2_quartic_gauge_coefficient":str(coeffs(2,0)[5]),
  "SU6_nf31_coefficients":{"CF":str(cf),"K":str(K),"b0":str(b0),"A0":str(A),"B0":str(B),"C0":str(C),"discriminant":str(disc),"roots":[str(root_minus),str(root_plus)]},
  "positive_trajectory_RK4_from_0.1":traj_low,
  "positive_trajectory_RK4_from_0.4":traj_mid,
  "flow_signs":"P positive below lower root, negative between roots, positive above upper root",
  "figure_arrow_intervals":{"roots_x":[x_lower,x_upper],"arrows":arrows,
   "valid":"right below lower root; left between roots; right above upper root"}
 },
 "flow_svg_sha256":hashlib.sha256(svg_path.read_bytes()).hexdigest(),
 "scope":"algebraic and numerical checks of the stated one-loop single-quartic SU(N) fundamental specialization; not an all-orders or nonperturbative stability result"
}
print(json.dumps(out,indent=2))
