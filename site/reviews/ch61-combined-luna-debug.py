# Preliminary connecting map H^-1(source quotient) -> H^0(field-only).
import json,hashlib
from pathlib import Path
from collections import defaultdict
import sympy as S
r=Path('book/reviews');p=Path('book/research/ch61-antifield-s-map-luna-certificate.json');x=json.loads(p.read_text(encoding='utf8'));lam,v=S.symbols('lambda v')
def key(t):
 def jets(z):return tuple((a,tuple(c),tuple(d)) for a,c,d in z)
 return jets(t['even_jets']),jets(t['odd_jets'])
def load(name):
 z=json.loads((r/name).read_text(encoding='utf8'));return [{key(t):S.Rational(t['coefficient']) for t in col} for col in z['basis_polynomials']]
def multiply_v(poly,n):return {(tuple(sorted(ev+tuple([('v',(),())]*n))),od):co for (ev,od),co in poly.items()}
fields=[];labels=[]
for filename,label in [('ch61-terra-puregauge-ghost0-common-basis.json','pure'),('ch61-terra-WW_phi2-ghost0-common-basis.json','WWphi2'),('ch61-terra-divW_phi2-ghost0-common-basis.json','divWphi2'),('ch61-terra-W_phi_dphi-ghost0-common-basis.json','Wphidphi'),('ch61-terra-phi_boxphi-ghost0-common-basis.json','phiboxphi'),('ch61-terra-dphi_dphi-ghost0-common-basis.json','dphidphi'),('ch61-terra-scalar4-ghost0-common-basis.json','phi4')]:
 block=load(filename);fields+=block;labels += [(label,j) for j in range(len(block))]
block=load('ch61-terra-scalar2-ghost0-common-basis.json');fields += [multiply_v(q,2) for q in block];labels += [('v2phi2',j) for j in range(len(block))]
block=load('ch61-terra-scalar0-ghost0-common-basis.json');fields += [multiply_v(q,4) for q in block];labels += [('v4',j) for j in range(len(block))]
def divergence(col):
 out=defaultdict(lambda:S.S.Zero)
 for t in col:
  mu=t['free_lorentz_index'];ev,od=key(t);assert not od;co=S.Rational(t['coefficient'])
  for i,(sp,c,d) in enumerate(ev):
   if sp=='v':continue
   q=list(ev);q[i]=(sp,c,tuple(sorted(d+(mu,))));out[(tuple(sorted(q)),())]+=co
 return {k:z for k,z in out.items() if z}
curr=[];clabel=[]
for name in ('puregauge','mixed'):
 z=json.loads((r/('ch61-terra-'+name+'-ghost0-common-currents.json')).read_text(encoding='utf8'));curr += [divergence(c) for c in z['basis_polynomials']];clabel += [(name,j) for j in range(len(z['basis_polynomials']))]
M=S.Matrix(x['s_maps_source_component_coordinates']['-1']['matrix']);bcpath=Path('book/research/ch61-antifield-basis-luna-certificate.json');bc=json.loads(bcpath.read_text(encoding='utf8'));D0=S.Matrix(next(q['divergence_matrix'] for q in bc['current_divergence_maps'] if q['ghost_number']==0));Krel=S.Matrix.hstack(*M.row_join(D0).nullspace());K=Krel[:6,:];assert K.shape==(6,4) and Krel[6:,:]==S.zeros(1,4) and M*K==S.zeros(8,4)
# Parse v powers from symbolic coefficients into universal parameter tokens.
images=[]
for col in x['s_images']['-1']:
 q=defaultdict(lambda:S.S.Zero)
 for term in col:
  ev,od=key(term);coef=S.sympify(term['coefficient'].replace('lambda','lam'),locals={'lam':lam,'v':v})
  for (power,),coeff in S.Poly(coef,v).terms():q[(tuple(sorted(ev+tuple([('v',(),())]*power))),od)]+=coeff
 images.append({k:z for k,z in q.items() if z})
proj=[]
for j in range(K.cols):
 q=defaultdict(lambda:S.S.Zero)
 for i,col in enumerate(images):
  for k,z in col.items():q[k]+=K[i,j]*z
 q={k:S.expand(z) for k,z in q.items() if S.expand(z)!=0};assert all(all(t[0] not in ('KW','Kphi','L') for t in ev+od) for ev,od in q),j;proj.append(q)
columns=fields+curr;keys=sorted(set().union(*(set(z) for z in columns+proj)));idx={k:i for i,k in enumerate(keys)};T=S.zeros(len(keys),len(columns));B=S.zeros(len(keys),len(proj))
for j,col in enumerate(columns):
 for k,z in col.items():T[idx[k],j]=z
for j,col in enumerate(proj):
 for k,z in col.items():B[idx[k],j]=z
piv=T.rref()[1];P=T[:,list(piv)];Z=(P.T*P).inv()*P.T*B;assert P*Z==B
# Resolve the image into kinetic, quartic, v² scalar and total derivatives.
kinrec=json.loads((r/'ch61-terra-mixed-gamma0-certificate.json').read_text(encoding='utf8'));kc=[S.Rational(a) for a in kinrec['covariant_kinetic_coordinates']]
assert len(kc)==13
kin=T[:,10:23]*S.Matrix(kc);quart=T[:,23];mass=T[:,24];C=T[:,len(fields):];U=kin.row_join(quart).row_join(mass).row_join(C);up=U.rref()[1];Ub=U[:,list(up)];UZ=(Ub.T*Ub).inv()*Ub.T*B;assert Ub*UZ==B
# Independent debug: scalar constant-field monomial and coefficient reconciliation.
for kk,ii in idx.items():
 if kk[1]==() and all(sp=='phi' and comp==(0,) and der==() for sp,comp,der in kk[0]):
  print('phi0^n key',kk,'Trow',list(T[ii,:]),'Brow',list(B[ii,:]))
print('direct B scalar rows:',[(i,labels[i],list(B[ii,:])) for i in range(len(fields)) if labels[i][0] in ('phi4','v2phi2','v4') for kk,ii in idx.items() if kk[1]==() and kk[0] and all(sp=='phi' and comp==(0,) and der==() for sp,comp,der in kk[0])])
record={'scope':'preliminary source quotient gh−1 connecting representatives projected onto field density plus current columns; λ,v symbolic; no full source-cohomology claim','source_map_certificate_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'field_input_sha256':{str(q):hashlib.sha256(q.read_bytes()).hexdigest() for q in [r/'ch61-terra-puregauge-ghost0-common-basis.json',r/'ch61-terra-WW_phi2-ghost0-common-basis.json',r/'ch61-terra-divW_phi2-ghost0-common-basis.json',r/'ch61-terra-W_phi_dphi-ghost0-common-basis.json',r/'ch61-terra-phi_boxphi-ghost0-common-basis.json',r/'ch61-terra-dphi_dphi-ghost0-common-basis.json',r/'ch61-terra-scalar4-ghost0-common-basis.json',r/'ch61-terra-scalar2-ghost0-common-basis.json',r/'ch61-terra-scalar0-ghost0-common-basis.json',r/'ch61-terra-puregauge-ghost0-common-currents.json',r/'ch61-terra-mixed-ghost0-common-currents.json',r/'ch61-terra-mixed-gamma0-certificate.json']},'source_basis_certificate_sha256':hashlib.sha256(bcpath.read_bytes()).hexdigest(),'source_ghost_minus1_relative_kernel_with_current':Krel.tolist(),'source_ghost_minus1_kernel':K.tolist(),'source_current_for_all_relative_primitive_columns_zero':True,'kinetic_quartic_mass_current_pivots':list(up),'kinetic_quartic_mass_current_coordinates':UZ.tolist(),'field_column_labels':labels,'current_column_labels':clabel,'independent_column_indices':list(piv),'connecting_coordinates':Z.tolist(),'source_component_cancellation_verified':True,'field_plus_divergence_exact_residual_zero':True,'raw_field_plus_current_image_rank_over_Q_lambda':Z.rank(),'relative_field_class_image_rank_over_Q_lambda':T[:,len(fields):].row_join(B).rank()-T[:,len(fields):].rank()}
(r/'ch61-combined-luna-debug.json').write_text(json.dumps(record,indent=2,default=str)+'\n',encoding='utf8')
print('PASS source -1 kernel',K.cols,'field+current representation exact; relative image rank',record['relative_field_class_image_rank_over_Q_lambda'],flush=True)
