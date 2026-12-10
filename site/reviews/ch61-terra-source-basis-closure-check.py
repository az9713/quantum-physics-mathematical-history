# Independent closure check for Luna source-basis raw multidegree blocks.
import runpy
from itertools import combinations
from pathlib import Path
m=runpy.run_path('book/research/ch61-antifield-basis-luna.py')
checks=0
for vector,builder in [(False,m['raw_density_blocks']),(True,m['raw_current_blocks'])]:
 for label,keys in builder().items():
  allowed=set(keys)
  for item in keys:
   if vector:free,key=item
   else:key=item
   for a in range(3):
    for k,c in m['apply_generator'](key,su2=a).items():
     if c:assert ((free,k) if vector else k) in allowed,(label,item,'SU2',a,k)
    checks+=1
   for x,y in combinations(range(4),2):
    for k,c in m['apply_generator'](key,lorentz=(x,y)).items():
     if c:assert ((free,k) if vector else k) in allowed,(label,item,'SO4',(x,y),k)
    if vector:
     for new in (x,y):
      if new!=free and free in (x,y):assert (new,key) in allowed,(label,item,'free',new)
    checks+=1
print('PASS source raw density/current blocks are closed under all nine infinitesimal generators:',checks,'applications')
