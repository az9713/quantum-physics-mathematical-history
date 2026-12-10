# Exact gamma^2 on unshifted scalar and gauge jets under the shared conventions.
import runpy
from pathlib import Path
m=runpy.run_path(str(Path('book/reviews/ch61-terra-mixed-h1-check.py')))
gamma0=m['m']['gamma'];gamma1=m['gamma1'];count=0
for kind,n in [('phi',4),('W',12)]:
 for i in range(n):
  comp=(i,) if kind=='phi' else (i//4,i%4)
  for der in [(),(0,), (1,2)]:
   p={(((kind,comp,der),),()):1}
   assert not gamma1(gamma0(p)),(kind,comp,der)
   count+=1
print('PASS exact gamma^2 on',count,'scalar/gauge component jets including first/second derivatives')
