# Complete scalar-degree-two field-only H1 via raw-component gamma and divergence maps.
import runpy,json
from pathlib import Path
from collections import defaultdict
from itertools import product
import sympy as S
root=Path('book/reviews');m=runpy.run_path(str(root/'ch61-terra-mixed-gamma0-check.py'));h0=runpy.run_path(str(root/'ch61-terra-mixed-div1-check.py'));target=m['target'];X0=m['X'];D1=h0['D1'];J=m['J'];currents1=h0['currents']; labels1=h0['labels']
def wedge(odd):
 if len(set(odd))<len(odd):return (),0
 n=sum(odd[i]>odd[j] for i in range(len(odd)) for j in range(i+1,len(odd)))
 return tuple(sorted(odd)),(-1)**n
def emit(out,even,odd,co,prefix=None):
 o,sg=wedge(odd)
 if sg and co:
  key=(tuple(sorted(even)),o) if prefix is None else (prefix,tuple(sorted(even)),o)
  out[key]+=co*sg
def gamma1(poly):
 out=defaultdict(lambda:S.S.Zero)
 for (even,odd),co in poly.items():
  assert len(odd)==1
  for pos,(species,comp,der) in enumerate(even):
   rest=list(even[:pos]+even[pos+1:])
   if species=='W':
    a,mu=comp;emit(out,rest,[('c',(a,),tuple(sorted(der+(mu,))))]+list(odd),co)
    for mask in range(1<<len(der)):
     j=tuple(der[i] for i in range(len(der)) if mask&(1<<i));k=tuple(der[i] for i in range(len(der)) if not mask&(1<<i))
     for b,c in product(range(3),repeat=2):
      e=S.LeviCivita(a,b,c)
      if e:emit(out,rest+[('W',(b,mu),j)],[('c',(c,),k)]+list(odd),co*e)
   elif species=='phi':
    i=comp[0]
    for mask in range(1<<len(der)):
     j=tuple(der[q] for q in range(len(der)) if mask&(1<<q));k=tuple(der[q] for q in range(len(der)) if not mask&(1<<q))
     for a,t in product(range(3),range(4)):
      if J[a][i,t]:emit(out,rest+[('phi',(t,),j)],[('c',(a,),k)]+list(odd),-co*J[a][i,t])
  _,(a,),der=odd[0]
  for mask in range(1<<len(der)):
   j=tuple(der[i] for i in range(len(der)) if mask&(1<<i));k=tuple(der[i] for i in range(len(der)) if not mask&(1<<i))
   for b,c in product(range(3),repeat=2):
    e=S.LeviCivita(a,b,c)
    if e:emit(out,even,[('c',(b,),j),('c',(c,),k)],-co*e/2)
 return {k:v for k,v in out.items() if v}
# c^a -> (1/2)epsilon^a_bc c^b c^c is an adjoint intertwiner.
currents2=[];labels2=[]
for p,label in zip(currents1,labels1):
 if label[0] not in ('c_W_phi2','c_phi_dphi'):continue
 q=defaultdict(lambda:S.S.Zero)
 for (mu,even,odd),co in p.items():
  _,(a,),der=odd[0];assert not der
  for b,c in product(range(3),repeat=2):
   e=S.LeviCivita(a,b,c)
   if e:emit(q,even,[('c',(b,),()),('c',(c,),())],co*e/2,prefix=mu)
 currents2.append({k:v for k,v in q.items() if v});labels2.append(('cc_'+label[0],label[1]))
# From c W phi^2 replace the free-index vector W by derivative ghost.
for p,label in zip(currents1,labels1):
 if label[0]!='c_W_phi2':continue
 q=defaultdict(lambda:S.S.Zero)
 for (mu,even,odd),co in p.items():
  ws=[(i,j) for i,j in enumerate(even) if j[0]=='W'];assert len(ws)==1
  pos,(_, (a,nu), der)=ws[0];assert mu==nu and not der
  emit(q,list(even[:pos]+even[pos+1:]),list(odd)+[('c',(a,),(mu,))],co,prefix=mu)
 currents2.append({k:v for k,v in q.items() if v});labels2.append(('c_dc_phi2',label[1]))
assert len(currents2)==12
def div2(poly):
 out=defaultdict(lambda:S.S.Zero)
 for (mu,even,odd),co in poly.items():
  for i,(species,comp,der) in enumerate(even):emit(out,even[:i]+even[i+1:]+((species,comp,tuple(sorted(der+(mu,)))),),odd,co)
  for i,(species,comp,der) in enumerate(odd):emit(out,even,odd[:i]+odd[i+1:]+((species,comp,tuple(sorted(der+(mu,)))),),co*((-1)**(len(odd)-i-1)))
 return {k:v for k,v in out.items() if v}
gimages=[gamma1(p) for p in target];dimages=[div2(p) for p in currents2];keys=sorted(set().union(*(set(p) for p in gimages+dimages)));ix={k:i for i,k in enumerate(keys)};G=S.zeros(len(keys),len(gimages));D=S.zeros(len(keys),len(dimages))
for j,p in enumerate(gimages):
 for k,v in p.items():G[ix[k],j]=v
for j,p in enumerate(dimages):
 for k,v in p.items():D[ix[k],j]=v
assert G*X0==S.zeros(G.rows,X0.cols)
assert D.row_join(G*D1).rank()==D.rank()
M=G.row_join(D);ns=M.nullspace();N=S.Matrix.hstack(*ns);A=N[:G.cols,:];E=X0.row_join(D1);R=E.rref()[1];Eb=E[:,list(R)];Z=(Eb.T*Eb).inv()*Eb.T*A
assert M*N==S.zeros(M.rows,N.cols)
closed=G.cols-M.rank()+D.rank();denom=E.rank();quot=closed-denom
assert Eb*Z==A
record={'target_component_keys':keys,'two_ghost_current_labels':labels2,'gamma1_sparse':[(i,j,str(G[i,j])) for i in range(G.rows) for j in range(G.cols) if G[i,j]],'D2_sparse':[(i,j,str(D[i,j])) for i in range(D.rows) for j in range(D.cols) if D[i,j]],'scope':'dimension 4 scalar degree 2 ghost 1, field/ghost only, no parameters, antifields or negative-ghost primitives','raw_target_component_count':len(keys),'gamma1_shape':list(G.shape),'D2_shape':list(D.shape),'gamma1_rank':G.rank(),'D2_rank':D.rank(),'combined_rank':M.rank(),'closed_projection_dim':closed,'denominator_rank':denom,'quotient_dim':quot,'gamma_squared_zero':True,'gamma_d_compatibility':True,'relative_kernel_basis':N.tolist(),'denominator_pivot_columns':list(R),'primitive_coordinates':Z.tolist(),'all_primitives_verified':Eb*Z==A,'full_source_extended_claim':False}
(root/'ch61-terra-mixed-h1-certificate.json').write_text(json.dumps(record,indent=2,default=str)+'\n',encoding='utf8')
print('mixed H1',record['gamma1_shape'],'D2rank',D.rank(),'closed',closed,'denominator',denom,'quotient',quot,'primitive check',record['all_primitives_verified'],flush=True)
