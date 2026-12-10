import sympy as s,json,hashlib
from pathlib import Path
E,eps=s.symbols('E eps',positive=True); f=s.exp(-E**2/(2*eps**2))/(s.sqrt(2*s.pi)*eps);norm=s.simplify(4*s.pi*s.integrate(E*f*f,(E,0,s.oo)));assert norm==1
eta=s.Matrix(s.symbols('e0:3',real=True));u=s.Matrix(s.symbols('u0:3',real=True));T=(u*eta.T-eta*u.T)/(eta.dot(eta));assert all(s.simplify(z)==0 for z in T+T.T);assert all(s.simplify(x)==0 for x in T*eta-(u-eta*(eta.dot(u)/eta.dot(eta))))
out={'chapter_sha256':hashlib.sha256(Path('book/chapters/ch53.html').read_bytes()).hexdigest(),'sympy':s.__version__,'gaussian_normalization':str(norm),'antisymmetric_generator_action':'u-eta*(eta.u)/(eta.eta)','scope':'support checks, not proof or independent review'};Path('book/research/ch53-symbolic-results.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
