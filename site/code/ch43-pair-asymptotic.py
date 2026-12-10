from pathlib import Path
import json,sys,platform,hashlib
import numpy as np, matplotlib,matplotlib.pyplot as plt
root=Path(__file__).resolve().parents[1]
z=np.geomspace(100,1e6,200); L=np.log(2*z)
s=16/9*L-104/27; f=28/9*L-218/27
assert np.all(s>0) and np.all(f>0)
ratio=s/f; ratio1966=ratio/4; assert abs((16/9)/(28/9)-4/7)<1e-15
plt.rcParams.update({'svg.fonttype':'none','font.size':11})
fig,ax=plt.subplots(figsize=(7,4));fig.patch.set_facecolor('#101a2a');ax.set_facecolor('#101a2a');ax.semilogx(z,ratio,color='#7dd3fc',lw=2,label='1934 printed coefficients');ax.semilogx(z,ratio1966,color='#c4b5fd',lw=2,label='1966 displayed coefficients');ax.axhline(4/7,color='#f5c26b',ls='--',label='1934 limit 4/7');ax.axhline(1/7,color='#a7f3d0',ls='--',label='1966 limit 1/7')
ax.set_xlabel('photon energy / rest energy',color='white');ax.set_ylabel('scalar / spinor cross-section',color='white');ax.tick_params(colors='white');ax.grid(alpha=.2);ax.legend(facecolor='#17243a',labelcolor='white');fig.tight_layout()
out=root/'figures/ch43-pair-asymptotic.svg';fig.savefig(out,facecolor=fig.get_facecolor());plt.close(fig)
data={'energy_ratio':z.tolist(),'scalar_over_C':s.tolist(),'spinor_over_C':f.tolist(),'ratio_1934':ratio.tolist(),'ratio_1966_displayed':ratio1966.tolist(),'definition':'L=ln(2E/mc^2); scalar/C=16L/9-104/27; spinor/C=28L/9-218/27; 1934 asymptotic Born expressions PW pp.729-730; 1966 indexed scalar coefficients are one quarter; matching conventions and limits not yet established','units':'dimensionless energy and cross-section ratios','environment':{'python':sys.version,'numpy':np.__version__,'matplotlib':matplotlib.__version__,'platform':platform.platform()},'svg_sha256':hashlib.sha256(out.read_bytes()).hexdigest()}
(root/'research/ch43-pair-asymptotic-data.json').write_text(json.dumps(data,indent=2),encoding='utf-8');print(data['svg_sha256'])
