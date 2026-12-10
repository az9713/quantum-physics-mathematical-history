import math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# Dimensionless g=a=b=1 and h=k=s; exact SU(2) transport.
s = np.linspace(0, 2, 401, dtype=np.float64)
exact = 1 - 2*np.sin(s/2)**4
leading = 1 - s**4/8
fig, ax = plt.subplots(figsize=(8, 4.5), constrained_layout=True)
fig.patch.set_facecolor('#101820')
ax.set_facecolor('#101820')
ax.plot(s, exact, color='#73daca', lw=2.5, label='Exact loop trace')
ax.plot(s, leading, color='#f3c66d', ls='--', lw=2, label='Small-loop leading term')
ax.set(xlabel='Side length s (inverse-energy units)', ylabel='tr W / 2', xlim=(0,2), ylim=(-1.1,1.1))
ax.grid(alpha=.25)
ax.legend(facecolor='#101820', labelcolor='white')
ax.tick_params(colors='white')
ax.xaxis.label.set_color('white'); ax.yaxis.label.set_color('white')
for spine in ax.spines.values(): spine.set_color('white')
fig.savefig('book/research/ch48-loop.svg', facecolor=fig.get_facecolor())
print('numpy', np.__version__, 'matplotlib', matplotlib.__version__)
for x in (.2,1.,2.):
    e=1-2*math.sin(x/2)**4; p=1-x**4/8
    print(f's={x:.1f}: exact={e:.9f}, leading={p:.9f}, difference={e-p:.9f}')
assert abs(exact[0]-1)<1e-15
