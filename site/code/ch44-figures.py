import numpy as np
from scipy.integrate import quad
import matplotlib
matplotlib.use('Agg')
matplotlib.rcParams['svg.hashsalt']='ch44-kn-v1'
import matplotlib.pyplot as plt
import json, platform, hashlib
from pathlib import Path
# Dimensionless d sigma / d Omega in units alpha^2/mu^2.
def angular(u,x):
    y=1/(1+x*(1-u))
    return .5*y*y*(y+1/y-(1-u*u))
def ratio(x):
    return 2*np.pi*quad(lambda u: angular(u,x),-1,1,epsabs=1e-12,epsrel=1e-12)[0]/(8*np.pi/3)
fig,ax=plt.subplots(1,2,figsize=(11,4.2),layout='constrained')
u=np.linspace(-1,1,1001); theta=np.degrees(np.arccos(u))[::-1]
for x in [0,0.1,1,10]: ax[0].plot(theta,angular(u,x)[::-1],label=f'x = {x:g}')
ax[0].set(xlabel='Scattering angle θ (degrees)',ylabel='(dσ/dΩ) / (α²/μ²)',xlim=(0,180),ylim=(0,1.05)); ax[0].legend()
xs=np.logspace(-3,2,300); ys=np.array([ratio(float(x)) for x in xs]); np.savetxt('book/research/ch44-angular-data.csv',np.column_stack([theta]+[angular(u,x)[::-1] for x in [0,.1,1,10]]),delimiter=',',header='theta_degrees,x_0,x_0p1,x_1,x_10',comments='',fmt='%.17g'); np.savetxt('book/research/ch44-total-data.csv',np.column_stack([xs,ys]),delimiter=',',header='x,total_over_thomson',comments='',fmt='%.17g'); ax[1].semilogx(xs,ys); ax[1].set(xlabel='Incident energy x = ω/μ',ylabel='σ / σT',ylim=(0,1.05));
for a in ax:a.grid(alpha=.25)
p=Path('book/figures/ch44-klein-nishina.svg');fig.savefig(p,metadata={'Date':None});plt.close(fig)
results={'description':'tree-level electron-rest-frame unpolarized scattering; x dimensionless; angular units alpha^2/mu^2','quadrature':'scipy.integrate.quad epsabs=epsrel=1e-12','python':platform.python_version(),'numpy':np.__version__,'scipy':__import__('scipy').__version__,'matplotlib':matplotlib.__version__,'ratios':{str(x):ratio(x) for x in [0,0.001,0.1,1,10,100]},'forward_angles':{str(x):float(angular(1,x)) for x in [0,0.1,1,10]},'svg_sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
Path('book/research/ch44-figure-output.json').write_text(json.dumps(results,indent=2),encoding='utf8');print(json.dumps(results,indent=2))
