# Exact gamma map from scalar-degree-two ghost-zero to ghost-one dimension-four invariant blocks.
import json
from pathlib import Path
from collections import defaultdict
from itertools import product
import sympy as S
root=Path('book/reviews'); I=S.I
pauli=[S.Matrix([[0,1],[1,0]]),S.Matrix([[0,-I],[I,0]]),S.Matrix([[1,0],[0,-1]])]
def realify(M):
 R=S.zeros(4)
 for i,j in product(range(2),repeat=2):
  z=M[i,j];R[2*i,2*j]=S.re(z);R[2*i,2*j+1]=-S.im(z);R[2*i+1,2*j]=S.im(z);R[2*i+1,2*j+1]=S.re(z)
 return R
J=[realify(-I*p/2) for p in pauli]
def load(file):
 x=json.loads((root/file).read_text(encoding='utf8'));res=[]
 for poly in x['basis_polynomials']:
  d={}
  for term in poly:
   def convert(v):return tuple((s,tuple(c),tuple(q)) for s,c,q in v)
   d[(convert(term['even_jets']),convert(term['odd_jets']))]=S.Rational(term['coefficient'])
  res.append(d)
 return res
snames=['WW_phi2','divW_phi2','W_phi_dphi','phi_boxphi','dphi_dphi']
tnames=['cwwphi2','c_divW_phi2','dc_W_phi2','c_W_phi_dphi','c_dphi_dphi','boxc_phi2','c_phi_boxphi','dc_phi_dphi']
sources=[p for n in snames for p in load('ch61-terra-'+n+'-ghost0-common-basis.json')]
target=[p for n in tnames for p in load('ch61-terra-'+n+'-common-basis.json')]
assert len(sources)==13 and len(target)==36
def emit(out,even,odd,co):
 if co:out[(tuple(sorted(even)),tuple(sorted(odd)))]+=co
def gamma(p):
 out=defaultdict(lambda:S.S.Zero)
 for (even,odd),co in p.items():
  assert not odd
  for pos,(species,comp,der) in enumerate(even):
   rest=list(even[:pos]+even[pos+1:])
   if species=='W':
    a,mu=comp;emit(out,rest,[('c',(a,),tuple(sorted(der+(mu,))))],co)
    for mask in range(1<<len(der)):
     j=tuple(der[i] for i in range(len(der)) if mask&(1<<i));k=tuple(der[i] for i in range(len(der)) if not mask&(1<<i))
     for b,c in product(range(3),repeat=2):
      eps=S.LeviCivita(a,b,c)
      if eps:emit(out,rest+[('W',(b,mu),j)],[('c',(c,),k)],co*eps)
   elif species=='phi':
    i=comp[0]
    for mask in range(1<<len(der)):
     j=tuple(der[q] for q in range(len(der)) if mask&(1<<q));k=tuple(der[q] for q in range(len(der)) if not mask&(1<<q))
     for a,t in product(range(3),range(4)):
      if J[a][i,t]:emit(out,rest+[('phi',(t,),j)],[('c',(a,),k)],-co*J[a][i,t])
   else:raise ValueError(species)
 return {k:v for k,v in out.items() if v}
images=[gamma(p) for p in sources];keys=sorted(set().union(*(set(p) for p in target+images)));index={key:i for i,key in enumerate(keys)}
T=S.zeros(len(keys),len(target));B=S.zeros(len(keys),len(images))
for col,p in enumerate(target):
 for k,v in p.items():T[index[k],col]=v
for col,p in enumerate(images):
 for k,v in p.items():B[index[k],col]=v
G=T.T*T;assert G.rank()==len(target);X=G.inv()*T.T*B;assert T*X==B
# Independently construct the covariant scalar kinetic polynomial.
kin=defaultdict(lambda:S.S.Zero)
for mu,i in product(range(4),repeat=2):
 terms=[(('phi',(i,),(mu,)),S.S.One)]
 # A term in D phi is a two-jet product; retain it as a tuple.
 pieces=[((('phi',(i,),(mu,)),),S.S.One)]
 for a,j in product(range(3),range(4)):
  if J[a][i,j]:pieces.append(((('W',(a,mu),()),('phi',(j,),())),J[a][i,j]))
 for left,lc in pieces:
  for right,rc in pieces:kin[(tuple(sorted(left+right)),())]+=lc*rc
kin={k:v for k,v in kin.items() if v};assert not gamma(kin)
skeys=sorted(set().union(*(set(p) for p in sources+[kin])));sidx={k:i for i,k in enumerate(skeys)};Q=S.zeros(len(skeys),len(sources));kv=S.zeros(len(skeys),1)
for j,p in enumerate(sources):
 for k,v in p.items():Q[sidx[k],j]=v
for k,v in kin.items():kv[sidx[k],0]=v
coords=(Q.T*Q).inv()*Q.T*kv;assert Q*coords==kv and X*coords==S.zeros(X.rows,1)
result={'scope':'gamma map, dimension four, scalar degree two, ghost zero to ghost one, no parameters or antifields; before d quotient','source_blocks':snames,'target_blocks':tnames,'source_dim':len(sources),'target_dim':len(target),'component_keys':len(keys),'matrix':X.tolist(),'rank':X.rank(),'kernel_basis':[v.T.tolist()[0] for v in X.nullspace()],'residual_zero':True,'covariant_kinetic_coordinates':list(coords),'covariant_kinetic_is_in_kernel':True,'cohomology_claim':False}
(root/'ch61-terra-mixed-gamma0-certificate.json').write_text(json.dumps(result,indent=2,default=str)+'\n',encoding='utf8')
print('PASS mixed gamma0 source',len(sources),'target',len(target),'rank',X.rank(),'kernel',len(X.nullspace()),'zero residual')
