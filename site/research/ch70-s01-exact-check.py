from fractions import Fraction
from collections import defaultdict
from math import factorial
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "research" / "ch70-s01-exact-check.json"

# Monomial order is x^a y^b c^u b^v, with c before b.
def add(dst, mon, value):
    if value:
        dst[mon] += value

def differential(v):
    out = defaultdict(int)
    for (a,b,c,g),coef in v.items():
        if a and not c:
            add(out,(a-1,b,1,g),a*coef)  # +c d_x
        if g:
            add(out,(a,b+1,c,0),-((-1)**c)*coef)  # -y d_L/db
    return {m:c for m,c in out.items() if c}

def homotopy(v):
    out = defaultdict(int)
    for (a,b,c,g),coef in v.items():
        if c:
            add(out,(a+1,b,0,g),coef)  # +x d_L/dc
        if b and not g:
            add(out,(a,b-1,c,1),-b*((-1)**c)*coef)  # -b d_y, reordered to c before b
    return {m:c for m,c in out.items() if c}

def compose(f,g,v):
    return f(g(v))

tested=0
for a in range(5):
    for b in range(5):
        for c in (0,1):
            for ghost_b in (0,1):
                v={(a,b,c,ghost_b):1}
                dv=differential(v); hv=homotopy(v)
                assert not differential(dv), ("d^2",a,b,c,ghost_b)
                assert not homotopy(hv), ("h^2",a,b,c,ghost_b)
                lhs=compose(differential,homotopy,v)
                rhs=compose(homotopy,differential,v)
                anticom=defaultdict(int); expected=defaultdict(int)
                for mon,val in lhs.items(): anticom[mon]+=val
                for mon,val in rhs.items(): anticom[mon]+=val
                anticom={m:k for m,k in anticom.items() if k}
                expected={(a,b,c,ghost_b):a+b+c+ghost_b}
                expected={m:k for m,k in expected.items() if k}
                assert anticom==expected,("{d,h}",a,b,c,ghost_b,anticom,expected)
                tested+=1

# Exact DDF zero-mode residue and reference-momentum identities in α'=1/2 units.
alpha=Fraction(1,2)
qp=-Fraction(1,1)/(2*alpha)
ddf_residues=[]
for m in range(1,9):
    residue=-2*alpha*m*qp
    assert residue==m
    ddf_residues.append(str(residue))
mass_shell=[]
for N in range(9):
    p2=Fraction(N-1,1)/alpha
    p0sq=p2+2*N*qp
    assert p0sq==-Fraction(1,1)/alpha
    mass_shell.append(str(p0sq))

# Occupation-basis DDF norms for repeated identical quanta, n^k k!.
occupation_norms={}
for mode,count in [(1,2),(2,3),(4,1)]:
    norm=(mode**count)*factorial(count)
    occupation_norms[f"mode_{mode}_count_{count}"]=norm
assert occupation_norms=={"mode_1_count_2":2,"mode_2_count_3":48,"mode_4_count_1":4}

# Coefficients of product_{n>=1}(1-x^n)^(-24), by exact integer convolution.
degree=8
coeff=[0]*(degree+1); coeff[0]=1
for mode in range(1,degree+1):
    updated=[0]*(degree+1)
    for olddeg,old in enumerate(coeff):
        if not old: continue
        for count in range((degree-olddeg)//mode+1):
            # 24 bosonic species: number of weak compositions into 24 colors.
            from math import comb
            updated[olddeg+count*mode]+=old*comb(count+23,23)
    coeff=updated

record={
    "quartet_monomials_checked":tested,
    "quartet_identities":{"d_squared_zero":True,"h_squared_zero":True,"anticommutator_is_number_operator":True},
    "ddf_residues_alpha_prime_half":ddf_residues,
    "reference_mass_shell_p0_squared_alpha_prime_half":mass_shell,
    "transverse_fock_dimensions_levels_0_to_8":coeff,
    "repeated_ddf_occupation_norms":occupation_norms,
    "limitations":"Finite algebra checks supplement the displayed all-level proof; they do not establish the filtered-complex theorem or DDF contour identities."
}
OUT.write_text(json.dumps(record,indent=2)+"\n",encoding="utf-8")
print(json.dumps(record,indent=2))
