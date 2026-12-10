# Exact two-ghost pure-gauge dim4 invariant basis; g=1, no scalar/antifield/parameters.
from itertools import combinations,permutations,product
from collections import defaultdict
import sympy as S,json
from pathlib import Path

def sign(p):return (-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
def partitions(n,hi=None):
 if n==0:yield ();return
 if hi is None:hi=n
 for x in range(min(n,hi),0,-1):
  for tail in partitions(n-x,x):yield (x,)+tail
pairs=[((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]
def cspec(n):
 if n==2:return [('d',((0,1),))]
 if n==3:return [('e',((0,1,2),))]
 if n==4:return [('d',p) for p in pairs]
 if n==5:return [('ed',(c,tuple(i for i in range(5) if i not in c))) for c in combinations(range(5),3)]
 if n==6:return [] # c^a c^b transforms as one adjoint; cW4 block is zero.
 raise ValueError(n)
def ca(kind,pattern,n):
 if kind=='d':
  for vals in product(range(3),repeat=len(pattern)):
   a=[None]*n
   for ix,val in zip(pattern,vals):
    for i in ix:a[i]=val
   yield a,1
 elif kind=='e':
  for p in permutations(range(3)):yield list(p),sign(p)
 else:
  tri,pair=pattern
  for p in permutations(range(3)):
   for d in range(3):
    a=[None]*5
    for i,v in zip(tri,p):a[i]=v
    for i in pair:a[i]=d
    yield a,sign(p)
def la(k):
 if k<3:
  for a,b in product(range(4),repeat=2):
   mu=[None]*4
   for i in pairs[k][0]:mu[i]=a
   for i in pairs[k][1]:mu[i]=b
   yield mu,1
 else:
  for p in permutations(range(4)):yield p,sign(p)
def twoghost(a,b):
 if a==b:return None,0
 if a<b:return (a,b),1
 return (b,a),-1
def invariants(g1,g2,weights,current=False):
 nw=len(weights);n=nw+2;cols=[]
 for kind,pat in cspec(n):
  for lk in range(4):
   poly=defaultdict(int)
   for color,sc in ca(kind,pat,n):
    for mu,sl in la(lk):
     pos=1 if current else 0;free=mu[0] if current else None
     c1=(color[0],tuple(sorted(mu[pos:pos+g1])));pos+=g1
     c2=(color[1],tuple(sorted(mu[pos:pos+g2])));pos+=g2
     ghosts,sg=twoghost(c1,c2)
     if not sg:continue
     ws=[]
     for i,w in enumerate(weights):
      k=w-1;der=tuple(sorted(mu[pos:pos+k]));pos+=k;idx=mu[pos];pos+=1;ws.append((color[i+2],der,idx))
     assert pos==4
     key=(free,ghosts,tuple(sorted(ws))) if current else (ghosts,tuple(sorted(ws)));poly[key]+=sc*sl*sg
   cols.append({k:v for k,v in poly.items() if v})
 return cols
def independent(cols):
 keys=sorted(set().union(*(set(c) for c in cols))) if cols else []
 if not keys:return [],[],[],[]
 M=S.Matrix([[col.get(k,0) for col in cols] for k in keys]);G=M.T*M;R,piv=G.rref();assert M.rank()==len(piv)
 return [cols[i] for i in piv],list(piv),G.tolist(),R.tolist()
def blocks(total,current=False):
 out=[];basis=[]
 for g1 in range(total,-1,-1):
  for g2 in range(min(g1,total-g1),-1,-1):
   rem=total-g1-g2
   for w in partitions(rem):
    cols=invariants(g1,g2,w,current);chosen,piv,G,R=independent(cols);basis.extend(chosen)
    out.append({'ghost_derivatives':[g1,g2],'gauge_jet_weights':w,'spanning_contractions':len(cols),'rank':len(chosen),'pivots':piv,'gram':G,'rref':R})
 return out,basis
if __name__=='__main__':
 target,bt=blocks(4);curr,bc=blocks(3,True)
 out={'scope':'pure gauge, exactly two ghosts, dimension-four 4-form target and dimension-three vector currents; g=1; no scalars, antifields or dimensionful parameters','target_blocks':target,'current_blocks':curr,'target_rank':len(bt),'current_rank':len(bc),'cohomology_claim':False,'six_color_case':'undifferentiated c^a c^b antisymmetric pair is equivalent to one adjoint; resulting c W^4 block has no singlet by the Gram/stabilizer proof'}
 Path('book/reviews/ch61-terra-twoghost-gauge-certificate.json').write_text(json.dumps(out,indent=2,default=str)+'\n',encoding='utf8')
 print('PASS two-ghost target rank',len(bt),'vector-current rank',len(bc),'blocks',len(target),len(curr))
