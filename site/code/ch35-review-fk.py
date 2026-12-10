"""Independent exact finite FK/spin and stochastic-order checks."""
from pathlib import Path
import itertools,json,hashlib
import numpy as np
B=Path(__file__).resolve().parents[1];out={'sha256':hashlib.sha256((B/'chapters/ch35.html').read_bytes()).hexdigest(),'cases':[]}
edges=[(0,1),(1,2),(2,3),(3,0)];n=4
for K in [[.2,.4,.7,1.1],[.001,.03,2.,.8]]:
 p=1-np.exp(-2*np.array(K));laws=[]
 for wired in [False,True]:
  spins=np.array([s for s in itertools.product([-1,1],repeat=n) if not wired or s[0]==s[2]==1]);sw=np.exp([sum(k*s[i]*s[j] for k,(i,j) in zip(K,edges)) for s in spins]);Z=sum(sw);sw/=Z;bm=[];connect=[]
  for mask in range(16):
   par=list(range(n))
   def root(i):
    while par[i]!=i:i=par[i]
    return i
   def union(i,j):par[root(i)]=root(j)
   if wired:union(0,2)
   for k,(i,j) in enumerate(edges):
    if mask>>k&1:union(i,j)
   nc=len(set(root(i) for i in range(n)))-int(wired);bm.append(2**nc*np.prod([p[k] if mask>>k&1 else 1-p[k] for k in range(4)]));connect.append([[root(i)==root(j) for j in range(n)] for i in range(n)])
  fkZ=sum(bm);bm=np.array(bm)/fkZ;laws.append(bm);assert abs(np.log(Z)-sum(K)-np.log(fkZ))<2e-13
  connection=np.einsum('m,mij->ij',bm,np.array(connect));corr=np.einsum('m,mi,mj->ij',sw,spins,spins)
  if not wired:assert np.max(abs(connection-corr))<2e-13
  else:assert abs(sw@spins[:,1]-connection[1,0])<2e-13
  for k,(i,j) in enumerate(edges):
   mean=sum(bm[m] for m in range(16) if m>>k&1);assert abs(mean-p[k]*(1+corr[i,j])/2)<2e-13
  for k in range(4):
   for rest in range(16):
    if rest>>k&1:continue
    # Both conditional probabilities obey the explicit uniform finite-energy bracket.
    cond=bm[rest|(1<<k)]/(bm[rest]+bm[rest|(1<<k)]);assert p[k]/(2-p[k])-1e-13<=cond<=p[k]+1e-13
 upper=[]
 for m in range(1<<16):
  event=np.array([m>>i&1 for i in range(16)])
  if all(not event[i] or all(event[i|(1<<k)] for k in range(4)) for i in range(16)):upper.append(event)
 upper=np.array(upper);assert len(upper)==168
 diffs=upper@(laws[1]-laws[0]);assert min(diffs)>-2e-13
 # All pairs of increasing event indicators satisfy association, not just edge pairs.
 for law in laws:
  means=upper@law;cov=(upper*law)@upper.T-means[:,None]*means[None,:];assert cov.min()>-2e-13
 out['cases'].append({'couplings':K,'increasing_events':len(upper),'association_event_pairs_each_boundary':len(upper)**2,'minimum_wired_minus_free_event_probability':float(min(diffs))})
(B/'reviews/ch35-review-fk-results.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
