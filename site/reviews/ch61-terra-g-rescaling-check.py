# Formal normalization check for fixed nonzero g.
import sympy as S
g,lam,v,phip,Fp,Dp,swp,skp,wp,kp,lp,scp=S.symbols('g lambda v phi_prime F_prime D_prime sW_prime sK_prime W_prime K_prime L_prime sc_prime', nonzero=True)
# F_g(W)=F_1(Wprime)/g and D_g phi=D_1 phi_prime/g; phi=phi_prime/g, v=vprime/g.
vp=S.symbols('v_prime');original=-Fp**2/(4*g**2)+Dp**2/(2*g**2)-lam*(phip**2-vp**2)**2/(4*g**4)
target=-Fp**2/4+Dp**2/2-(lam/g**2)*(phip**2-vp**2)**2/4
assert S.simplify(g**2*original-target)==0
# Source actions: K=Kprime/g, sW=sWprime/g; L=Lprime/g, sc=scprime/g.
assert S.simplify(g**2*(kp/g)*(swp/g)-kp*swp)==0
assert S.simplify(g**2*(lp/g)*(scp/g)-lp*scp)==0
# Source-left odd differential on each rescaled coordinate: s qprime=g s q and s Kprime=g s K.
assert S.simplify(g*(swp/g)-swp)==0 and S.simplify(g*(skp/g)-skp)==0
print('PASS g nonzero action, parameter and source normalization identities')
