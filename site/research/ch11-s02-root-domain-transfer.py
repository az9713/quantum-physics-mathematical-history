"""Reconstruct prior frozen bytes, proving the exact one-paragraph repair."""
from pathlib import Path
import hashlib,json,re
B=Path(__file__).resolve().parents[1];p=B/'chapters/ch11-s02.html'
current=p.read_bytes();m=re.search(rb'<p>A continuum can be included.*?</p>',current,re.S);assert m
old=r"""<p>A continuum can be included without pretending it is a countable set of normalizable eigenvectors. Let \(P_H(B)\) be the spectral projection of a self-adjoint, lower-bounded \(H\), and define the finite positive measure \(\mu(B)=\langle x_jn|P_H(B)x_jn\rangle\). If \(x_j|n\rangle\) lies in the quadratic-form domain and \(\int|E-E_n|\,d\mu(E)&lt;\infty\), the spectral theorem gives</p>""".encode('utf-8')
before=current[:m.start()]+old+current[m.end():]
h=lambda b:hashlib.sha256(b).hexdigest()
expected='9dd33209c7d279e7d1a4f1c4c0261b40aef7dd685027dc2d70dff24db016f5c7'
assert h(before)==expected,{'reconstructed':h(before),'expected':expected}
out=B/'research/ch11-s02-before-root-domain-repair.html';out.write_bytes(before)
report={'change':'One mathematical continuum-hypotheses paragraph replaced; all other bytes unchanged. New mathematical verification and historical provenance transfer remain independently required.','prior_html_sha256':expected,'current_html_sha256':h(current),'prior_snapshot':out.relative_to(B).as_posix(),'exact_reversal_reproduces_prior_freeze':True,'old_paragraph':old.decode(),'new_paragraph':m.group().decode()}
(B/'research/ch11-s02-root-domain-repair.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k:v for k,v in report.items() if 'paragraph' not in k}))
