from pathlib import Path
import sympy as sp, json, sys, platform
x,y,z=sp.symbols('x y z',real=True);r2=x*x+y*y+z*z;p=sp.expand(r2**2)
D=lambda a:sum(sp.diff(a,t,2) for t in (x,y,z))
literal=sp.expand(p-r2*D(p)/16)
projected=sp.expand(p-r2*D(p)/14+r2**2*D(D(p))/280)
assert sp.expand(literal+p/4)==0 and sp.expand(D(literal)+5*r2)==0 and projected==0
harmonic=sp.expand((x+sp.I*y)**4)
assert sp.expand(D(harmonic))==0 and sp.expand(harmonic-r2*D(harmonic)/16-harmonic)==0
report={'input':'(x^2+y^2+z^2)^2','literal':'p-r^2 Delta p/16','literal_result':str(literal),'literal_trace':str(sp.expand(D(literal))),'stf_result':str(projected),'harmonic_input_check':'(x+i y)^4 is harmonic and unchanged by the single-trace map','assumption':'literal symmetrized expression on unrestricted rank-four tensors; p=r^4 lies outside Fierz physical STF domain, so this does not refute his restricted construction; full kernel review pending','sympy':sp.__version__,'python':sys.version,'platform':platform.platform()}
Path('book/research/ch43-rank4-audit-check.json').write_text(json.dumps(report,indent=2),encoding='utf-8');print(json.dumps(report,indent=2))
