from itertools import combinations,permutations,product
from collections import defaultdict,Counter
from math import comb
import sympy as S,json
from pathlib import Path

def sign(p):return (-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
def partitions(n,hi=None):
 if n==0:yield ();return
 if hi is None:hi=n
 for x in range(min(n,hi),1-1,-1):
  for tail in partitions(n-x,x):yield (x,)+tail
pairs4=[((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]
def color_generators(n):
 if n==1:return []
 if n==2:return [('delta',((0,1),))]
 if n==3:return [('epsilon',((0,1,2),))]
 if n==4:return [('delta',p) for p in pairs4]
 if n==5:return [('epsdelta',(c,tuple(i for i in range(5) if i not in c))) for c in combinations(range(5),3)]
 raise ValueError(n)
def color_assign(kind,pattern,n):
 if kind=='delta':
  for vals in product(range(3),repeat=len(pattern)):
   a=[None]*n
   for ix,val in zip(pattern,vals):
    for i in ix:a[i]=val
   yield a,1
 elif kind=='epsilon':
  for p in permutations(range(3)):yield list(p),sign(p)
 else:
  tri,pair=pattern
  for p in permutations(range(3)):
   for d in range(3):
    a=[None]*5
    for i,val in zip(tri,p):a[i]=val
    for i in pair:a[i]=d
    yield a,sign(p)
def lorentz(k):
 if k<3:
  for a,b in product(range(4),repeat=2):
   mu=[None]*4
   for i in pairs4[k][0]:mu[i]=a
   for i in pairs4[k][1]:mu[i]=b
   yield mu,1
 else:
  for p in permutations(range(4)):yield p,sign(p)
def raw_count(g,weights):
 n=3*comb(g+3,3)
 for w,m in Counter(weights).items():
  species=12*comb(w+2,3);n*=comb(species+m-1,m)
 return n
blocks=[]
for g in range(5):
 for weights in partitions(4-g):
  nw=len(weights); specs=color_generators(nw+1);columns=[];keys=set()
  for kind,pattern in specs:
   for lk in range(4):
    poly=defaultdict(int)
    for colors,sc in color_assign(kind,pattern,nw+1):
     for mu,sl in lorentz(lk):
      off=g;gjet=(colors[0],tuple(sorted(mu[:g])));ws=[]
      for i,w in enumerate(weights):
       k=w-1;der=tuple(sorted(mu[off:off+k]));off+=k;idx=mu[off];off+=1;ws.append((colors[i+1],der,idx))
      assert off==4
      key=(gjet,tuple(sorted(ws)));poly[key]+=sc*sl
    poly={key:v for key,v in poly.items() if v};columns.append(poly);keys.update(poly)
  keys=sorted(keys)
  if columns and keys:
   M=S.Matrix([[col.get(k,0) for col in columns] for k in keys]);G=M.T*M;R,piv=G.rref();rank=len(piv);assert rank==M.rank();gram=G.tolist();rref=R.tolist();null=[list(v) for v in G.nullspace()]
  else:rank=0;piv=();gram=[];rref=[];null=[]
  blocks.append({'ghost_derivatives':g,'gauge_jet_weights':weights,'raw_dimension':raw_count(g,weights),'spanning_contractions':len(columns),'rank':rank,'pivots':list(piv),'gram':gram,'rref':rref,'nullspace':null})
assert sum(x['rank'] for x in blocks if x['ghost_derivatives']==0)==9
out={'scope':'pure gauge, exactly one ghost with arbitrary symmetrized derivatives, no antifields/scalars/parameter insertions, total dimension exactly four, before d and s quotient','blocks':blocks,'total_rank':sum(x['rank'] for x in blocks),'cohomology_claim':False,'certificate':'exact integer contractions and rational Gram RREF; tensor generation must be proved separately'}
Path('book/reviews/ch61-terra-oneghost-gauge-certificate.json').write_text(json.dumps(out,indent=2,default=str)+'\n',encoding='utf8')
for x in blocks:print('ghost derivatives',x['ghost_derivatives'],'W weights',x['gauge_jet_weights'],'raw',x['raw_dimension'],'rank',x['rank'])
print('total rank',out['total_rank'])
