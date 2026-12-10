import numpy as np
rng=np.random.default_rng(6262)
for n in range(2,9):
 for trial in range(30):
  h=rng.normal(size=n);h-=h.mean();d=(h*h).sum()
  adj=sum((h[i]-h[j])**2 for i in range(n) for j in range(n))
  anti=sum((h[i]+h[j])**2 for i in range(n) for j in range(i+1,n))
  sym=anti+4*d
  assert np.isclose(adj,2*n*d) and np.isclose(anti,(n-2)*d) and np.isclose(sym,(n+2)*d)
print('PASS: SU(N) weight-index identities N=2..8, 30 traceless samples each; does not prove the general theorem')
