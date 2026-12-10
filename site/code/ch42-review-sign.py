"""Direct JP mode commutator against the differential expression and modern mode."""
import numpy as np,json
from pathlib import Path
R={}
rng=np.random.default_rng(184)
def test(n,v):
 r=float(np.max(np.abs(v)));assert r<1e-11
 R[n]=max(R.get(n,0.),r)
for _ in range(150):
 q=rng.normal(size=3);r=np.linalg.norm(q);n=q/r
 e=np.cross(n,rng.normal(size=3));e/=np.linalg.norm(e)
 B=np.stack([e,np.cross(n,e)],axis=1)
 x,y=rng.normal(size=(2,4))
 theta=lambda z:2*np.pi*(q@z[1:]-r*z[0])
 a,b=theta(x),theta(y)
 bracket=1j*r*(np.cos(a)*np.sin(b)-np.sin(a)*np.cos(b))
 EE=bracket*B@B.T
 EH=bracket*[email omitted](n,B.T)
 Delta=2*np.sin(b-a)/r
 test('EE',EE-1j/2*(r*r*np.eye(3)-np.outer(q,q))*Delta)
 test('EH',EH-1j/2*r*np.cross(q,np.eye(3))*Delta)
 modern=r/2*(np.exp(1j*(a-b))-np.exp(-1j*(a-b)))*B@B.T
 test('opposite_same_i',EE+modern)
print(R)
(Path(__file__).resolve().parents[1]/'research/ch42-review-sign.json').write_text(json.dumps(R,indent=2))
