from pathlib import Path
import csv,hashlib,json,math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch,Circle
P=Path(__file__).resolve().parent
fig,ax=plt.subplots(figsize=(9,3.2),layout='constrained')
for left,color in [(0,'#287c87'),(2,'#b35a21')]:
 for radius in [.48,-.48]:
  ax.add_patch(FancyArrowPatch((left,0),(left+2,0),connectionstyle=f'arc3,rad={radius}',arrowstyle='-',lw=2.6,color=color))
for x,name,color in [(0,'L','#287c87'),(2,'C','#6b5ca8'),(4,'R','#b35a21')]:
 ax.add_patch(Circle((x,0),.065,color=color,zorder=4));ax.text(x,-.28,name,ha='center',fontsize=13)
for end,x in [(0,-.7),(4,4.7)]:
 for y in [.55,-.55]:ax.annotate('',xy=(end,0),xytext=(x,y),arrowprops={'arrowstyle':'->','color':'#39424a','lw':1.3})
for x,name in [(1,r'$\gamma_L$'),(3,r'$\gamma_R$')]:ax.text(x,.69,name,ha='center',fontsize=15)
for x,name in [(1,r'$k_1$'),(3,r'$k_2$')]:ax.text(x,.32,name,ha='center',fontsize=11)
for x,name in [(1,r'$q-k_1$'),(3,r'$q-k_2$')]:ax.text(x,-.72,name,ha='center',fontsize=11)
ax.text(2,1.04,r'$q=p_1+p_2=-(p_3+p_4)$',ha='center',fontsize=12)
ax.text(-.74,.59,r'$p_1$',ha='right');ax.text(-.74,-.59,r'$p_2$',ha='right')
ax.text(4.74,.59,r'$p_3$',ha='left');ax.text(4.74,-.59,r'$p_4$',ha='left')
ax.text(2,-.95,'Two proper bubbles; shared vertex C excludes their pair from a proper forest.',ha='center',fontsize=10)
ax.set(xlim=(-1.1,5.1),ylim=(-1.2,1.32));ax.axis('off')
fig.savefig(P/'b12-doublebubble-graph.svg',metadata={'Date':None});plt.close(fig)
x=np.linspace(0,5,321)
def finite(order):
 nodes,weights=np.polynomial.legendre.leggauss(order);u=(nodes+1)/2
 return -np.log1p(x[:,None]**2*(u*(1-u))[None,:])@(weights/2)
f=finite(128);check=finite(256);error=float(np.max(np.abs(f-check)))
assert error<1e-12
fig,axes=plt.subplots(1,2,figsize=(9,3.8),layout='constrained')
axes[0].plot(x,f,color='#287c87');axes[1].plot(x,f*f,color='#b35a21')
for a in axes:a.set_xlabel(r'$Q/m$');a.grid(alpha=.14);a.spines[['top','right']].set_visible(False)
axes[0].set_ylabel(r'$f=16\pi^2 F$');axes[1].set_ylabel(r'$g=(16\pi^2)^2 R=f^2$')
fig.savefig(P/'b12-doublebubble-finite.svg',metadata={'Date':None});plt.close(fig)
with (P/'b12-doublebubble.csv').open('w',encoding='utf-8',newline='') as stream:
 writer=csv.writer(stream);writer.writerow(['Q_over_m','scaled_F','scaled_R'])
 writer.writerows(zip(x,f,f*f))
names=['b12-doublebubble-graph.svg','b12-doublebubble-finite.svg','b12-doublebubble.csv']
data={'model':'normalized massive Euclidean two-bubble graph; coupling and symmetry factors suppressed','rows':len(x),'quadrature_orders':[128,256],'max_absolute_difference':error,'claim':'finite numerical illustration of independently proved analytic limits','hashes':{n:hashlib.sha256((P/n).read_bytes()).hexdigest() for n in names}}
(P/'b12-doublebubble-manifest.json').write_text(json.dumps(data,indent=2)+'\n',encoding='utf-8');print(json.dumps(data))
