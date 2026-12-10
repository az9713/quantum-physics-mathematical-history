from sympy import S, pi, sqrt, simplify
from sympy.physics.wigner import clebsch_gordan, wigner_d_small
from sympy.functions.special.polynomials import legendre
D={u:wigner_d_small(2,t) for u,t in [(S(1),S(0)),(S(0),pi/2),(S(1)/2,pi/3)]}
for M in range(-5,6):
 p4={m:sum(clebsch_gordan(4,1,5,m,q,M)**2 for q in range(-1,2) if m+q==M) for m in range(-4,5)}
 p2={r:sum(p4[m]*clebsch_gordan(2,2,4,r,m-r,m)**2 for m in range(-4,5) if abs(m-r)<=2) for r in range(-2,3)}
 for u,d in D.items():
  results=[]
  for pops,ji,jf in [(p4,4,2),(p2,2,0)]:
   total=sum(pop*clebsch_gordan(jf,2,ji,mf,mi-mf,mi)**2*sum(d[2-(mi-mf),2-lam]**2 for lam in (-1,1)) for mi,pop in pops.items() for mf in range(-jf,jf+1) if abs(mi-mf)<=2)
   results.append(simplify(S(5)/2*total))
  q2=S(3*M*M-30)/45;q4=S(35*M**4-875*M*M+2520)/2520
  target=1-S(5)/7*q2*legendre(2,u)-S(2)/7*q4*legendre(4,u)
  assert all(simplify(v-target)==0 for v in results),(M,u,results,target)
print('PASS: 11 pure parent substates, both lines, three exact polar cosines; independent SymPy CG/Wigner evaluation')
