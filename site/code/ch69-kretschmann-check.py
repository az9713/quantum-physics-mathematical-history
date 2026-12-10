import sympy as s,json,hashlib
from pathlib import Path
t,r,th,ph,a=s.symbols('t r theta phi a',positive=True);q=[t,r,th,ph];f=1-a/r;g=s.diag(f,-1/f,-r**2,-r**2*s.sin(th)**2);iv=g.inv();n=4
C=[[[s.simplify(sum(iv[i,j]*(s.diff(g[j,k],q[l])+s.diff(g[j,l],q[k])-s.diff(g[k,l],q[j]))/2 for j in range(n))) for l in range(n)] for k in range(n)] for i in range(n)]
R=[[[[s.simplify(s.diff(C[i][l][j],q[k])-s.diff(C[i][k][j],q[l])+sum(C[i][k][m]*C[m][l][j]-C[i][l][m]*C[m][k][j] for m in range(n))) for l in range(n)] for k in range(n)] for j in range(n)] for i in range(n)]
K=0
for i in range(n):
 for j in range(n):
  for k in range(n):
   for l in range(n):
    # diagonal metric: lower first index and raise all four
    K+=g[i,i]**2*R[i][j][k][l]**2*iv[i,i]*iv[j,j]*iv[k,k]*iv[l,l]
K=s.simplify(s.trigsimp(K));assert s.simplify(K-12*a*a/r**6)==0
p=Path('book/chapters/ch69.html');out={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'sympy':s.__version__,'kretschmann':str(K),'expected':'12*a**2/r**6','status':'pass; symbolic support only'};Path('book/research/ch69-kretschmann-results.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
