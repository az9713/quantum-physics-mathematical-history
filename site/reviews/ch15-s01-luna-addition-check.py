from __future__ import annotations
import hashlib, json
from pathlib import Path
import mpmath as mp

ROOT=Path(__file__).resolve().parents[1]
HTML=ROOT/'chapters'/'ch15-s01.html'
EXPECTED='445be0d551c005cc1698a4fae839488b21a5831dbce0d5474a186743448e35de'
assert hashlib.sha256(HTML.read_bytes()).hexdigest()==EXPECTED
NOTE=ROOT/'research'/'ch15-s01-bose-addition-crosswalk.md'
NOTE_SHA=hashlib.sha256(NOTE.read_bytes()).hexdigest()
mp.mp.dps=60
maxerr=mp.mpf(0)
cases=0
for N in range(1,9):
    for ia,ib,ig in ((1,2,3),(2,4,5),(3,1,6),(4,3,2),(5,2,4),(6,5,1),(7,4,6),(8,6,3)):
        theta=mp.pi*ia/11
        theta_p=mp.pi*ib/11
        gamma=mp.pi*ig/9
        c=mp.cos(theta)*mp.cos(theta_p)+mp.sin(theta)*mp.sin(theta_p)*mp.cos(gamma)
        rhs=mp.mpf(0)
        for ell in range(N):
            j=N-ell-1
            coeff=mp.power(2,2*(N-1))*(2*ell+1)*mp.factorial(ell)**2*mp.factorial(j)/mp.factorial(N+ell)
            F=mp.gegenbauer(j,ell+1,mp.cos(theta))/mp.power(2,j)
            Fp=mp.gegenbauer(j,ell+1,mp.cos(theta_p))/mp.power(2,j)
            rhs += coeff*(mp.sin(theta)*mp.sin(theta_p))**ell*F*Fp*mp.legendre(ell,mp.cos(gamma))
        # U_{N-1}(c)=sin(N Gamma)/sin Gamma, evaluated by a stable recurrence.
        if N==1:
            lhs=mp.mpf(1)
        else:
            u0,u1=mp.mpf(1),2*c
            for _ in range(1,N-1):
                u0,u1=u1,2*c*u1-u0
            lhs=u1
        maxerr=max(maxerr,abs(lhs-rhs))
        cases+=1
result={'chapter_sha256':EXPECTED,'crosswalk_note_sha256':NOTE_SHA,'cases':cases,'N_values':'1..8','max_abs_identity_residual':mp.nstr(maxerr,12),'source_F_to_standard_C_factor':'C_j^alpha=2^j F_j^alpha','source_coefficient_checked':True}
out=ROOT/'reviews'/'ch15-s01-luna-addition-check.json'
out.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,indent=2))
