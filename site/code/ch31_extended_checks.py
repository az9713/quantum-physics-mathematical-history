"""Additional finite checks independent of the prose derivations, author executed."""
from pathlib import Path
import json,numpy as np
from scipy.linalg import eigh
def annihilator(m,j):
    a=np.zeros((1<<m,1<<m))
    for bits in range(1<<m):
        if (bits>>j)&1:
            a[bits^(1<<j),bits]=(-1)**((bits&((1<<j)-1)).bit_count())
    return a
ROOT=Path(__file__).resolve().parents[1]
out={}
# Entire three-orbital two-hole spectrum versus spin-adapted blocks.
m=6;c=[annihilator(m,j) for j in range(m)]
n=[a.T@a for a in c]
ids=[b for b in range(1<<m) if b.bit_count()==2]
res=[]
for t in [.02,.2,.5]:
 D,Ud,Up=3.,8.,4.
 H=D*(n[4]+n[5])+Ud*(n[0]@n[1]+n[2]@n[3])+Up*n[4]@n[5]
 for site in [0,1]:
  for s in [0,1]:
   hop=c[2*site+s].T@c[4+s];H-=t*(hop+hop.T)
 exact=eigh(H[np.ix_(ids,ids)],eigvals_only=True)
 S=np.diag([0.,D,Ud,2*D+Up])
 for j,v in [(0,-np.sqrt(2)*t),(2,-np.sqrt(2)*t),(3,-2*t)]:S[1,j]=S[j,1]=v
 odd=np.array([[D,-np.sqrt(2)*t],[-np.sqrt(2)*t,Ud]])
 trip=np.array([[0.,-np.sqrt(2)*t],[-np.sqrt(2)*t,D]])
 predicted=np.sort(np.r_[eigh(S,eigvals_only=True),eigh(odd,eigvals_only=True),
  np.repeat(np.r_[eigh(trip,eigvals_only=True),D],3)])
 err=max(abs(exact-predicted));assert err<2e-13
 res.append(dict(t=t,full_CAR_vs_spin_blocks=err))
out["full_ligand_spectrum"]=res
# General finite projection, random real complex-Hermitian V with PVP=0.
rng=np.random.default_rng(310031);rows=[]
for trial in range(20):
 m,q=3,5;g=1.
 D=np.diag(np.linspace(g,2.,q))
 V=rng.normal(size=(m+q,m+q))+1j*rng.normal(size=(m+q,m+q))
 V=(V+V.conj().T)/2;V[:m,:m]=0
 V*=.15/np.linalg.norm(V,2)
 H=np.zeros_like(V);H[m:,m:]=D;H+=V
 ev,U=eigh(H);K=-V[:m,m:]@np.linalg.inv(D)@V[m:,:m]
 mu=eigh(K,eigvals_only=True);w=np.linalg.norm(V,2)
 err=max(abs(ev[:m]-mu));bound=w**3/(g-w)**2
 leakage=max(np.linalg.norm(U[m:,j])/np.linalg.norm(U[:m,j]) for j in range(m))
 assert err<bound and leakage<=w/(g-w)
 rows.append(dict(error=err,bound=bound,leakage=leakage))
out["projection_random"]=rows
# Exact two-spin HP compression against quadratic matrix.
hp=[]
for twiceS in [2,3,4,6,10]:
 S=twiceS/2;dim=twiceS+1
 a=np.diag(np.sqrt(np.arange(1,dim)),1);num=a.T@a;root=np.diag(np.sqrt(twiceS-np.arange(dim)))
 plus=root@a;minus=plus.T;sz=S*np.eye(dim)-num
 # B axis reversed: Sz=-sz, Splus=minus, Sminus=plus.
 exact=-np.kron(sz,sz)+.5*(np.kron(plus,plus)+np.kron(minus,minus))
 quad=-S*S*np.eye(dim*dim)+S*(np.kron(num,np.eye(dim))+np.kron(np.eye(dim),num)+np.kron(a,a)+np.kron(a.T,a.T))
 for K in range(twiceS):
  ids=[i*dim+j for i in range(K+1) for j in range(K+1)]
  err=np.linalg.norm((exact-quad)[np.ix_(ids,ids)],2)
  assert err<=3*K*K+2*K+1e-13
  hp.append(dict(S=S,K=K,error=err,bound=3*K*K+2*K))
out["HP_compression"]=hp
out["environment"]={"numpy":np.__version__,"seed":310031,"precision":"complex128/binary64","tolerances":{"ligand":2e-13,"HP":1e-13}}
(ROOT/"code"/"ch31-extended-results.json").write_text(json.dumps(out,indent=2),encoding="utf-8")
print(json.dumps({"full_ligand_max":max(x["full_CAR_vs_spin_blocks"] for x in res),"projection_trials":len(rows),"HP_cases":len(hp),"status":"All asserted checks passed"},indent=2))
