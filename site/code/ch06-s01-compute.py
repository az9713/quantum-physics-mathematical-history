"""Bohr 1913 Part II ring coefficients and Part III asymmetric example."""
import json
import mpmath as m
import sympy as s
m.mp.dps=45

def R(alpha):
    r=m.tan(alpha)**2
    f=lambda t: r**3/(r*r+1-2*r*m.cos(t))**m.mpf('1.5')
    return m.quad(f,[0,m.pi])/m.pi

u,v=m.findroot(lambda u,v:(3*u/(1+u*u)**m.mpf('1.5')-2/(u+v)**2,
                             3*v/(1+v*v)**m.mpf('1.5')-1/(u+v)**2),(1.45,.14))
F=1/(1+u*u)**m.mpf('1.5')+2/(1+v*v)**m.mpf('1.5')-1/m.sqrt(3)
G=(1-2*u*u)/(1+u*u)**m.mpf('2.5')+2*(1-2*v*v)/(1+v*v)**m.mpf('2.5')

# Independent exact symbolic Hessian of dimensionless energy in coordinates
# (a,z,b1,b2), with nucleus 1 at -b1 and nucleus 2 at +b2.
a,z,b,c=s.symbols('a z b c',positive=True,real=True)
energy=3/(2*a*a)-3/s.sqrt(a*a+(z+b)**2)-6/s.sqrt(a*a+(z-c)**2)+s.sqrt(3)/a+2/(b+c)
H=s.hessian(energy,(a,z,b,c))
hf=s.lambdify((a,z,b,c),H,'mpmath')
aa=1/F
h=m.matrix(hf(aa,0,u*aa,v*aa))
# Electronic block and nuclear relaxed Schur complement.
he=h[:2,:2]; hn=h[2:,2:]; cross=h[:2,2:]
schur=hn-cross.T*(he**-1)*cross
vals=m.eigsy(schur,eigvals_only=True)
out={'source_table_R':{str(x):str(R(m.radians(x))) for x in [20,25,30,35,40,50,55,60,65,70]},
     'u1':str(u),'u2':str(v),'F':str(F),'G':str(G),'height_margin':str(G-1/m.sqrt(3)),
     'a_over_a0':str(aa),'frequency_over_omega0':str(F**2),'binding_over_W0':str(3*F**2),
     'electronic_H':[[str(he[i,j]) for j in range(2)] for i in range(2)],
     'relaxed_nuclear_H':[[str(schur[i,j]) for j in range(2)] for i in range(2)],
     'nuclear_eigenvalues':[str(x) for x in vals]}
q=m.mpf('0.3058940545')
out['lithium_R_inner_outer']=str(R(m.atan(m.sqrt(q))))
out['lithium_R_outer_inner']=str(R(m.atan(1/m.sqrt(q))))
out['lithium_G1']=str(3-R(m.atan(m.sqrt(q))))
out['lithium_G2']=str(3-2*R(m.atan(1/m.sqrt(q))))
open('book/research/ch06-s01-results.json','w',encoding='utf-8').write(json.dumps(out,indent=2))
print(json.dumps(out,indent=2))
