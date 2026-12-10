from pathlib import Path
import json,numpy as np
B=Path(__file__).resolve().parents[1];K=.7;t=np.arctanh(np.exp(-2*K));C=np.cosh(2*K)*np.cosh(2*t);S=np.sinh(2*K)*np.sinh(2*t);gamma=lambda q:np.arccosh(C-S*np.cos(q));out=[]
for L in [4,6,8,10,12,16,20]:
 a=.5*sum(gamma((2*np.arange(L)+1)*np.pi/L));b=.5*sum(gamma(2*np.arange(L)*np.pi/L));lp=L/2*np.log(2*np.sinh(2*K))+a;gap=a-b
 record={'K':K,'L':L,'logarithmic_gap':float(gap),'absolute_eigenvalue_difference':float(np.exp(lp)*(-np.expm1(-gap)))}
 if L<=8:
  from scipy.linalg import eigh
  spins=1-2*(np.arange(2**L)[:,None]>>np.arange(L)&1);h=np.sum(spins*np.roll(spins,1,axis=1),axis=1);T=np.exp(K*(h[:,None]+h[None,:])/2+K*spins@spins.T);base=np.arange(2**(L-1));flip=2**L-1-base
  even=T[np.ix_(base,base)]+T[np.ix_(base,flip)];odd=T[np.ix_(base,base)]-T[np.ix_(base,flip)];ve=eigh(even,eigvals_only=True)[-1];vo=eigh(odd,eigvals_only=True)[-1];record['direct_matrix_absolute_difference']=float(ve-vo);assert abs((ve-vo)-record['absolute_eigenvalue_difference'])<1e-8
 out.append(record)
(B/'reviews/ch35-review-splitting-results.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
