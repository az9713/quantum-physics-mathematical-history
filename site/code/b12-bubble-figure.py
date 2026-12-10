from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parents[1]
x,w=np.polynomial.legendre.leggauss(160); x=(x+1)/2; w=w/2
z=np.linspace(0,3.8,381); h=np.log1p(z[:,None]*x*(1-x))@w
first=z/6; bound=(z/4)**2/(2*(1-z/4))
fig,ax=plt.subplots(1,2,figsize=(9,3.5),constrained_layout=True)
ax[0].plot(z,h,label='exact parameter integral'); ax[0].plot(z,first,'--',label='linear term')
ax[0].set(xlabel=r'$z=p^2/m^2$',ylabel=r'$-16\pi^2 B_R$'); ax[0].legend(fontsize=8)
ax[1].semilogy(z[1:],(first-h)[1:],label='absolute error'); ax[1].semilogy(z[1:],bound[1:],'--',label='uniform bound')
ax[1].set(xlabel=r'$z=p^2/m^2$',ylabel='dimensionless'); ax[1].legend(fontsize=8)
for a in ax: a.grid(alpha=.25)
fig.savefig(root/'figures/b12-bubble.svg');plt.close(fig)
assert np.all(first-h>=-1e-14) and np.all(first-h<=bound+1e-13)
print('160-point Gauss-Legendre; z=0..3.8 step .01; error bound verified at 381 samples')
print('z=1:',float(h[100]),'linear error:',float(first[100]-h[100]),'bound:',float(bound[100]))
