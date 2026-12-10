import csv,math
from pathlib import Path
rows=list(csv.DictReader(Path('book/research/ch66-braid-geometry.csv').open(encoding='utf8')))
d=[]
for r in rows:
 x1,y1,x2,y2=map(lambda k:float(r[k]),('particle_1_x','particle_1_y','particle_2_x','particle_2_y'))
 d.append(math.hypot(x1-x2,y1-y2))
print('count',len(rows),'separation_range',min(d),max(d),'start_phi',rows[0]['phi_exchange_rad'],'end_phi',rows[-1]['phi_exchange_rad'])
