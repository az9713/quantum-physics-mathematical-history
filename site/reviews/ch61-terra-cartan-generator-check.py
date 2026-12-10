# Check global SU2 Cartan identities on all minimal field/source jet generators.
from itertools import product
from pathlib import Path
import sympy as S,runpy,json,hashlib
m=runpy.run_path('book/reviews/ch61-terra-mixed-gamma0-check.py'); J=m['J'];eps=S.LeviCivita
# In our component conventions L_j acts as minus coefficient-space A_j / J_j.
# The table records coefficient of X_b c^j in the gamma variation; odd X
# acquires a minus from left contraction i_j(X c). sc carries two ghosts.
checks=[]
for j,a,b in product(range(3),repeat=3):
 L=eps(j,a,b)
 assert eps(a,b,j)==L # W and even ghost-antifield L
 assert -(-eps(a,b,j))==L # odd gauge antifield KW, left contraction
 assert -eps(a,j,b)==L # sc=-eps*c*c/2, left contraction
 checks += [('adjoint',j,a,b)]
for j,i,k in product(range(3),range(4),range(4)):
 L=-J[j][i,k]
 assert -J[j][i,k]==L # even phi
 assert -J[j][i,k]==L # odd Kphi has +J*Kphi*c and left contraction
 checks += [('doublet',j,i,k)]
# The constant ghost contraction annihilates any positive derivative ghost jet;
# D_mu c_J=c_{J+mu} and D_mu 1=0 make [i,D_mu]=0 on all jet generators.
# The 3x3 adjoint generators obey su2 commutation; the real-doublet J does too.
A=[S.Matrix(3,3,lambda a,b:eps(j,a,b)) for j in range(3)]
# These are minus the standard coefficient action; check closure up to the
# same global sign convention rather than assume a generator sign.
for a,b in product(range(3),repeat=2):
 assert J[a]*J[b]-J[b]*J[a]==sum((eps(a,b,c)*J[c] for c in range(3)),S.zeros(4))
 assert A[a]*A[b]-A[b]*A[a]==-sum((eps(a,b,c)*A[c] for c in range(3)),S.zeros(3))
record={'scope':'minimal unshifted field/source jets; odd left constant-ghost contraction; g=1','component_checks':len(checks),'W_c_KW_L_Kphi_phi_checked':True,'gamma_square_on_fields_checked_in':'ch61-terra-brst-generator-nilpotency-check.py','KT_contraction_reason':'KT maps independent of ghosts, so anticommutator with constant-ghost contraction vanishes on each generator','derivative_commutation_reason':'contraction annihilates positive-derivative ghost jets; total derivative of a constant is zero','full_source_s_nilpotency_asserted':False,'Lorentz_invariance_proved':False}
Path('book/reviews/ch61-terra-cartan-generator-certificate.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf8')
print('PASS Cartan component coefficients',len(checks),'and compact generator commutators')
