"""Independent cylindrical Coulomb quadrature, no prolate Green kernel.

Azimuth is integrated exactly with the complete elliptic integral. Staggered
Gauss meshes avoid evaluating the integrable logarithmic coincident singularity.
Convergence here is numerical evidence, not a certified quadrature remainder.
"""
from pathlib import Path
import numpy as np,json
from scipy.special import ellipk
from numpy.polynomial.legendre import leggauss
def mesh(n,R):
 t,w=leggauss(n);rho=(t+1)*5;wr=w*5;z=t*12;wz=w*12
 rr,zz=np.meshgrid(rho,z,indexing='ij');weights=wr[:,None]*wz[None,:]
 den=np.exp(-np.hypot(rr,zz-R/2)-np.hypot(rr,zz+R/2))/np.pi
 return rr.ravel(),zz.ravel(),(weights*rr*den).ravel()
out=[]
for n in [25,40,60,85,120]:
 R=1.5;r,z,w=mesh(n,R);q,v,a=mesh(n+1,R);val=0.
 for i in range(0,len(r),128):
  d=(r[i:i+128,None]+q)**2+(z[i:i+128,None]-v)**2
  m=4*r[i:i+128,None]*q/d
  kernel=8*np.pi*ellipk(m)/np.sqrt(d)
  val+=np.sum(w[i:i+128,None]*a*kernel)
 out.append({'n':n,'R':R,'K_Hartree':float(val),'radial_cutoff':10,'axial_cutoff':12})
p=Path(__file__).resolve().parents[1]/'reviews/ch28-review-direct-coulomb.json'
p.write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
