"""Author diagnostic: exact finite-row transfer versus NS covariance determinants."""
import json
import numpy as np
from scipy.linalg import eigh

rows=[]
for L in [4,6,8]:
    bits=np.arange(2**L)[:,None] >> np.arange(L) & 1
    spins=1-2*bits
    for Kh,Kv in [(0.7,0.6),(0.2,0.3),(0.5,0.4)]:
        horizontal=(spins*np.roll(spins,-1,axis=1)).sum(axis=1)
        T=np.exp(Kh*(horizontal[:,None]+horizontal[None,:])/2+Kv*(spins@spins.T))
        vals,vecs=eigh(T,subset_by_index=[2**L-1,2**L-1])
        prob=vecs[:,0]**2
        q=(2*np.arange(L)+1)*np.pi/L
        z=np.exp(1j*q)
        dual=np.arctanh(np.exp(-2*Kv))
        c,s=np.cosh(Kh),np.sinh(Kh)
        C,S=np.cosh(2*dual),np.sinh(2*dual)
        D=S*c*c-2*c*s*C/z+S*s*s/z**2
        raw=-z*D/np.abs(D)
        for r in range(1,L//2+1):
            exact=float(prob@(spins[:,0]*spins[:,r]))
            # Toeplitz convention T_ij=phi_(i-j), Fourier coefficient phi_k=int phi z^-k.
            A=np.array([[np.mean(raw*z**(-(i-j))) for j in range(r)] for i in range(r)])
            pred=np.linalg.det(A)
            rows.append(dict(L=L,Kh=Kh,Kv=Kv,r=r,exact=exact,det=float(pred.real),error=float(abs(pred-exact))))
assert max(x['error'] for x in rows)<2e-12,rows
print(json.dumps({'maximum_error':max(x['error'] for x in rows),'comparisons':rows},indent=2))
