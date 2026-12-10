import sympy as s,json,sys,platform
from pathlib import Path
m=s.Integer(1);p=s.Matrix([s.sqrt(2),1,0,0]);r=s.Matrix([s.sqrt(5),1,s.sqrt(3),0]);w=p[0]+r[0];k=s.Matrix([w,0,0,w]);q=p+r-k;eta=s.diag(1,-1,-1,-1)
dot=lambda a,b:(a.T*eta*b)[0]
T=2*eta-(2*p-k)*(2*r-q).T/(2*dot(p,k))-(2*r-k)*(2*p-q).T/(2*dot(r,k))
a=[s.simplify(v) for v in (k.T*eta*T)];b=[s.simplify(v) for v in (T*eta*q)]
assert a==[0]*4 and b==[0]*4
lhs=s.simplify(T[1,0]**2+T[2,0]**2);rhs=s.simplify(4/w**2*(r[0]**2*(p[1]**2+p[2]**2)/(p[0]-p[3])**2+p[0]**2*(r[1]**2+r[2]**2)/(r[0]-r[3])**2+2*p[0]*r[0]*(p[1]*r[1]+p[2]*r[2])/((p[0]-p[3])*(r[0]-r[3]))))
assert s.simplify(lhs-rhs)==0
result={'mass':str(m),'p':str(p.T),'r':str(r.T),'photon':str(k.T),'transfer':str(q.T),'k_ward':list(map(str,a)),'q_ward':list(map(str,b)),'polarization_sum_difference':str(s.simplify(lhs-rhs)),'note':'one exact kinematic example; does not replace general algebra','sympy':s.__version__,'python':sys.version,'platform':platform.platform()}
Path('book/research/ch43-born-check.json').write_text(json.dumps(result,indent=2),encoding='utf-8');print(json.dumps(result,indent=2))
