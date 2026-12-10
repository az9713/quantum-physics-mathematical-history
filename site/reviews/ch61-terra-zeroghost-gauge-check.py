from itertools import combinations,permutations,product
from collections import defaultdict,Counter
from math import comb
import sympy as S,json
from pathlib import Path

def sign(p):return (-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
def partitions(n,hi=None):
 if n==0:yield ();return
 if hi is None:hi=n
 for x in range(min(n,hi),0,-1):
  for tail in partitions(n-x,x):yield (x,)+tail
pairs4=[((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]
def colors(n):
 if n==1:return []
 if n==2:return [('delta',((0,1),))]
 if n==3:return [('eps',((0,1,2),))]
 if n==4:return [('delta',p) for p in pairs4]
 raise ValueError(n)
def assign(kind,pattern,n):
 if kind=='delta':
  for vals in product(range(3),repeat=len(pattern)):
   a=[None]*n
   for ix,val in zip(pattern,vals):
    for i in ix:a[i]=val
   yield a,1
 else:
  for p in permutations(range(3)):yield list(p),sign(p)
def lorentz(k):
 if k<3:
  for a,b in product(range(4),repeat=2):
   mu=[None]*4
   for i in pairs4[k][0]:mu[i]=a
   for i in pairs4[k][1]:mu[i]=b
   yield mu,1
 else:
  for p in permutations(range(4)):yield p,sign(p)
def raw_count(weights):
 n=1
 for w,m in Counter(weights).items():
  species=12*comb(w+2,3);n*=comb(species+m-1,m)
 return n
blocks=[]
for weights in partitions(4):
 nw=len(weights);cols=[];keys=set()
 for kind,pattern in colors(nw):
  for lk in range(4):
   poly=defaultdict(int)
   for color,sc in assign(kind,pattern,nw):
    for mu,sl in lorentz(lk):
     off=0;ws=[]
     for i,w in enumerate(weights):
      k=w-1;der=tuple(sorted(mu[off:off+k]));off+=k;idx=mu[off];off+=1;ws.append((color[i],der,idx))
     assert off==4
     poly[tuple(sorted(ws))]+=sc*sl
   poly={key:v for key,v in poly.items() if v};cols.append(poly);keys.update(poly)
 keys=sorted(keys)
 if cols and keys:
  M=S.Matrix([[col.get(k,0) for col in cols] for k in keys]);G=M.T*M;R,piv=G.rref();assert len(piv)==M.rank();gram=G.tolist();rref=R.tolist();null=[list(v) for v in G.nullspace()]
 else:piv=();gram=[];rref=[];null=[]
 blocks.append({'gauge_jet_weights':weights,'raw_dimension':raw_count(weights),'spanning_contractions':len(cols),'rank':len(piv),'pivots':list(piv),'gram':gram,'rref':rref,'nullspace':null})
out={'scope':'pure gauge, ghost number zero, no antifields/scalars/parameter insertions, total dimension exactly four, before d and s quotient','blocks':blocks,'total_rank':sum(x['rank'] for x in blocks),'cohomology_claim':False}
Path('book/reviews/ch61-terra-zeroghost-gauge-certificate.json').write_text(json.dumps(out,indent=2,default=str)+'\n',encoding='utf8')
for b in blocks:print('W weights',b['gauge_jet_weights'],'raw',b['raw_dimension'],'rank',b['rank'])
print('total rank',out['total_rank'])
