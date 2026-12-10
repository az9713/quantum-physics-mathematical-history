import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
import csv,json,hashlib,sys
root=Path(__file__).resolve().parents[1];x=np.linspace(4,8,401);y0=(2*x-1)/(32*np.pi);y2=(2-x)/(32*np.pi);y1=(x-4)/(96*np.pi)
plt.rcParams.update({'svg.hashsalt':'ch65-pions-v1','font.size':10});fig,ax=plt.subplots(figsize=(7,4.3),layout='constrained')
for y,label in [(y0,r'$t_0^0F^2/m^2$'),(y2,r'$t_0^2F^2/m^2$'),(y1,r'$t_1^1F^2/m^2$')]:ax.plot(x,y,label=label)
ax.axhline(0,color='black',lw=.7);ax.set(xlabel=r'$s/m^2$',ylabel='dimensionless scaled partial wave',title='Leading-order pion partial waves');ax.legend();path=root/'figures/ch65-pion-partial.svg';fig.savefig(path,metadata={'Date':None});plt.close(fig)
data=root/'research/ch65-pion-data.csv'
with data.open('w',newline='',encoding='utf8') as f:
 w=csv.writer(f);w.writerow(['s_over_m2','t00_F2_over_m2','t02_F2_over_m2','t11_F2_over_m2']);w.writerows(zip(x,y0,y2,y1))
r={'domain':'s/m² in [4,8], m>0; leading-order tree','grid_points':401,'threshold_scaled':{'t00':float(y0[0]),'t02':float(y2[0]),'t11':float(y1[0])},'python':sys.version.split()[0],'numpy':np.__version__,'matplotlib':matplotlib.__version__,'svg_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'csv_sha256':hashlib.sha256(data.read_bytes()).hexdigest()};(root/'research/ch65-pion-output.json').write_text(json.dumps(r,indent=2),encoding='utf8');print(json.dumps(r,indent=2))
