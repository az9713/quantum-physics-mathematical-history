import numpy as np,matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
import csv,json,hashlib,sys
root=Path(__file__).resolve().parents[1];x=np.linspace(-.98,.98,401);energy=1/np.sqrt(1-x*x);ce=(np.arcsin(x)+np.pi/2)/np.pi;cj=(np.arcsin(x)-x*np.sqrt(1-x*x)+np.pi/2)/np.pi
plt.rcParams.update({'svg.hashsalt':'ch70-rotating-v1','font.size':10});fig,ax=plt.subplots(1,2,figsize=(10,4),layout='constrained');ax[0].plot(x,energy);ax[0].set(xlabel=r'$x=\omega r$',ylabel=r'energy density / $T$',title='Local energy density');ax[1].plot(x,ce,label='energy fraction');ax[1].plot(x,cj,label='angular-momentum fraction');ax[1].set(xlabel=r'$x=\omega r$',ylabel='fraction from left endpoint',title='Cumulative conserved quantities');ax[1].legend();p=root/'figures/ch70-rotating.svg';fig.savefig(p,metadata={'Date':None});plt.close(fig)
d=root/'research/ch70-rotating-data.csv'
with d.open('w',encoding='utf8',newline='') as f:
 w=csv.writer(f);w.writerow(['x','energy_density_over_T','cumulative_energy','cumulative_J']);w.writerows(zip(x,energy,ce,cj))
r={'domain':'-0.98<=omega*r<=0.98; endpoints omitted','grid_points':len(x),'checks':{'energy_cumulative_at_zero':float(ce[200]),'angular_cumulative_at_zero':float(cj[200]),'density_at_zero':float(energy[200])},'python':sys.version.split()[0],'numpy':np.__version__,'matplotlib':matplotlib.__version__,'svg_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'csv_sha256':hashlib.sha256(d.read_bytes()).hexdigest()};(root/'research/ch70-rotating-output.json').write_text(json.dumps(r,indent=2),encoding='utf8');print(json.dumps(r,indent=2))
