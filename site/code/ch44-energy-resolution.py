from pathlib import Path
import numpy as np, scipy, matplotlib
from scipy.integrate import quad
matplotlib.rcParams['svg.hashsalt']='ch44-kernel-v1'
import matplotlib.pyplot as plt
import hashlib,json,platform
# u=Delta*tau; v=T/tau; kernel K_T(Delta)/tau=v/(2*pi)*sinc(v*u/2)^2.
def kernel(u,v):return v/(2*np.pi)*np.sinc(v*u/(2*np.pi))**2
u=np.linspace(-5,5,5001);np.savetxt('book/research/ch44-energy-resolution-data.csv',np.column_stack([u]+[kernel(u,v) for v in [2,5,10]]),delimiter=',',header='delta_tau,T_over_tau_2,T_over_tau_5,T_over_tau_10',comments='',fmt='%.17g');fig,ax=plt.subplots(figsize=(8,4.8),layout='constrained')
for v in [2,5,10]:ax.plot(u,kernel(u,v),label=f'T/τ = {v}')
ax.set(xlabel='Dimensionless detuning Δτ',ylabel='Resolution kernel Kₜ(Δ) / τ',xlim=(-5,5),ylim=(0,1.7));ax.grid(alpha=.25);ax.legend()
p=Path('book/figures/ch44-energy-resolution.svg');fig.savefig(p,metadata={'Date':None});plt.close(fig)
# A known analytic integral fixes the first main lobe; integrate for a separate plotted-window diagnostic.
items={}
for v in [2,5,10]:
 area,err=quad(lambda z:kernel(z,v),-5,5,epsabs=1e-12,epsrel=1e-12,limit=500)
 items[str(v)]={'visible_window_area':area,'quadrature_error_estimate':err,'peak':kernel(0,v)}
assert all(0<a['visible_window_area']<1 for a in items.values())
r={'definition':'K_T(Δ)=T/(2π) sinc²(ΔT/2); u=Δτ, v=T/τ; area in u is 1 over the whole line','inputs':'u in [-5,5], v in {2,5,10}, 5001 points','Python':platform.python_version(),'numpy':np.__version__,'scipy':scipy.__version__,'matplotlib':matplotlib.__version__,'quad':'epsabs=epsrel=1e-12, limit=500','results':items,'svg_sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
Path('book/research/ch44-energy-resolution-output.json').write_text(json.dumps(r,indent=2),encoding='utf8');print(json.dumps(r,indent=2))
