from pathlib import Path
import json
import numpy as np
I=np.eye(2,dtype=np.complex128)
sigma=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],dtype=np.complex128)
T=sigma/2
def V(axis,s): return np.cos(s/2)*I+1j*np.sin(s/2)*sigma[axis]
rows=[]
for s in (0.05,0.1,0.2,0.5,1.0,2.0):
 W=np.linalg.multi_dot([np.linalg.inv(V(1,s)),np.linalg.inv(V(0,s)),V(1,s),V(0,s)])
 numeric=float(np.trace(W).real/2); exact=float(1-2*np.sin(s/2)**4); leading=float(1-s**4/8)
 rows.append({'s':s,'matrix_trace_over_2':numeric,'closed_form':exact,'leading':leading,'matrix_residual':abs(numeric-exact),'remainder_over_s6':(exact-leading)/s**6})
F=T[2]
quad=float(2*np.trace(F@F).real)
out={'purpose':'Independent double-precision checks of selected explicit C48 formulas; not proofs.','environment':{'python_numpy':np.__version__,'dtype':'complex128 matrices; float64 outputs'},'constant_field':{'g':1,'a':1,'b':1,'F12_coefficients_Ta':[0,0,1],'2tr_F12_squared':quad},'loop_rows':rows,'max_loop_closed_form_residual':max(x['matrix_residual'] for x in rows)}
Path('book/research/math-ch48-luna-checks.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps(out,indent=2))
