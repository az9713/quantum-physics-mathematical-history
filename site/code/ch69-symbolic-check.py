import sympy as s,json,hashlib
from pathlib import Path
t,r,th,ph=s.symbols('t r theta phi',real=True); coords=[t,r,th,ph];P=s.Function('P')(r);L=s.Function('L')(r)
g=s.diag(s.exp(2*P),-s.exp(2*L),-r**2,-r**2*s.sin(th)**2);gi=g.inv(); n=4
C=[[[s.simplify(sum(gi[a,d]*(s.diff(g[d,b],coords[c])+s.diff(g[d,c],coords[b])-s.diff(g[b,c],coords[d]))/2 for d in range(n))) for c in range(n)] for b in range(n)] for a in range(n)]
R=[[s.simplify(sum(s.diff(C[k][i][j],coords[k])-s.diff(C[k][i][k],coords[j])+sum(C[k][k][q]*C[q][i][j]-C[k][j][q]*C[q][i][k] for q in range(n)) for k in range(n))) for j in range(n)] for i in range(n)]
expected=[s.exp(2*(P-L))*(s.diff(P,r,2)+s.diff(P,r)**2-s.diff(P,r)*s.diff(L,r)+2*s.diff(P,r)/r),-s.diff(P,r,2)-s.diff(P,r)**2+s.diff(P,r)*s.diff(L,r)+2*s.diff(L,r)/r,1-s.exp(-2*L)*(1+r*s.diff(P,r)-r*s.diff(L,r))]
assert all(s.simplify(R[i][i]-expected[i])==0 for i in range(3));assert s.simplify(R[3][3]-s.sin(th)**2*R[2][2])==0
assert all(s.simplify(R[i][j])==0 for i in range(n) for j in range(n) if i!=j)
x=s.symbols('x',positive=True);V=(1-1/x)/x**3;assert s.simplify(s.diff(V,x).subs(x,s.Rational(4,3)))==0;assert s.simplify(V.subs(x,s.Rational(4,3))-s.Rational(27,256))==0
out={'chapter_sha256':hashlib.sha256(Path('book/chapters/ch69.html').read_bytes()).hexdigest(),'sympy':s.__version__,'ricci_diagonal_and_offdiagonal':'pass','scalar_potential_maximum':'pass','scope':'symbolic checks support rather than replace analytical derivation'};Path('book/research/ch69-symbolic-results.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
