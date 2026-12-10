import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
g=np.geomspace(.01,.2,500); contact=1/g**2; magnetic=3*np.pi**2/(np.sqrt(2)*g)
fig,ax=plt.subplots(figsize=(7,4.2),layout='constrained')
ax.loglog(g,contact,label=r'contact: $-\ln S=1/g^2$')
ax.loglog(g,magnetic,label=r'long-range: $-\ln S=3\pi^2/(\sqrt{2}g)$')
ax.set(xlabel='Dimensionless coupling g',ylabel=r'Exponent $-\ln S$ (dimensionless)');ax.grid(alpha=.25,which='both');ax.legend();fig.savefig('book/research/ch68-gap.svg');fig.savefig('book/research/ch68-gap.png',dpi=150)
for z in [.01,.05,.2]:print(f'g={z:g}, contact_exponent={1/z**2:.9g}, longrange_exponent={3*np.pi**2/(np.sqrt(2)*z):.9g}')
print('crossing g=',np.sqrt(2)/(3*np.pi**2))
