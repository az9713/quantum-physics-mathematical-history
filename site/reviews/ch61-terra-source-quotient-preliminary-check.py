# Preliminary exact source-quotient relative linear algebra (does not assemble field parts).
from pathlib import Path
import json,hashlib
import sympy as S
bp=Path('book/research/ch61-antifield-basis-luna-certificate.json');sp=Path('book/research/ch61-antifield-s-map-luna-certificate.json');b=json.loads(bp.read_text(encoding='utf8'));x=json.loads(sp.read_text(encoding='utf8'));a=x['s_maps_source_component_coordinates'];M=[S.Matrix(a[str(k)]['matrix']) for k in (-1,0,1)];d={z['ghost_number']:S.Matrix(z['divergence_matrix']) for z in b['current_divergence_maps'] if z['current_count']};D0,D1=d[0],d[1]
assert M[1]*M[0]==S.zeros(7,6) and M[2]*M[1]==S.zeros(6,8)
assert D1.row_join(M[1]*D0).rank()==D1.rank() and M[2]*D1==S.zeros(6,1)
N0=S.Matrix.hstack(*M[1].row_join(D1).nullspace());A0=N0[:8,:];E0=M[0].row_join(D0);piv0=E0.rref()[1];B0=E0[:,list(piv0)];Z0=(B0.T*B0).inv()*B0.T*A0;assert B0*Z0==A0
N1=S.Matrix.hstack(*M[2].nullspace());E1=M[1].row_join(D1);piv1=E1.rref()[1];B1=E1[:,list(piv1)];Z1=(B1.T*B1).inv()*B1.T*N1;assert B1*Z1==N1
record={'scope':'source-component quotient of minimal invariant finite jet complex, g=1, at gh0 and gh1; source-free images discarded; independent source-map verification pending','basis_certificate_sha256':hashlib.sha256(bp.read_bytes()).hexdigest(),'source_map_certificate_sha256':hashlib.sha256(sp.read_bytes()).hexdigest(),'source_gamma_ranks':[t.rank() for t in M],'source_current_divergence_ranks':[D0.rank(),D1.rank()],'source_gamma_squared_zero':True,'source_gamma_d_compatible':True,'gh0_relative_kernel_basis':N0.tolist(),'gh0_denominator_pivots':list(piv0),'gh0_primitive_coordinates':Z0.tolist(),'gh1_relative_kernel_basis':N1.tolist(),'gh1_denominator_pivots':list(piv1),'gh1_primitive_coordinates':Z1.tolist(),'source_relative_H0_dimension':0,'source_relative_H1_dimension':0,'source_primitive_witnesses_verified':True,'full_source_extended_cohomology_claim':False}
Path('book/reviews/ch61-terra-source-quotient-preliminary-certificate.json').write_text(json.dumps(record,indent=2,default=str)+'\n',encoding='utf8')
print('PASS source quotient gh0 and gh1 relative dimensions zero; explicit source witnesses verified')
