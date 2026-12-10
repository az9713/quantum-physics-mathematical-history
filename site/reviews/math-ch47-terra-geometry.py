import math,xml.etree.ElementTree as ET,hashlib
from pathlib import Path
import sympy as s
th,phi,g,q,h,c=s.symbols('theta phi g q h c',real=True,nonzero=True)
A_N=g*(1-s.cos(th));A_S=-g*(1+s.cos(th));
print('north curvature residual',s.simplify(s.diff(A_N,th)-g*s.sin(th)))
print('south curvature residual',s.simplify(s.diff(A_S,th)-g*s.sin(th)))
print('overlap residual',s.simplify(A_N-A_S-2*g))
print('sphere flux',s.integrate(g*s.sin(th),(th,0,s.pi),(phi,0,2*s.pi)))
svg=Path('book/figures/ch47-patches.svg');tree=ET.parse(svg);p=next(e for e in tree.iter() if e.tag.endswith('polyline'));points=[tuple(map(float,z.split(','))) for z in p.get('points').split()];errs=[]
for i,(x,y) in enumerate(points):
 t=2*math.pi*i/360;errs.append(max(abs(x-(455+78*math.cos(t))),abs(y-(155-78*math.sin(t)))))
print('curve n=1 vertices',len(points),'max svg coordinate error',max(errs));print('hash',hashlib.sha256(svg.read_bytes()).hexdigest())
