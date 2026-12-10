from pathlib import Path
import csv, math, hashlib, json
p=Path('book/research'); spin=list(csv.DictReader((p/'ch50-spin-polarization.csv').open())); scat=list(csv.DictReader((p/'ch50-wushaknov-model.csv').open())); es=[];ec=[]
for row in spin:
 x=float(row['x=g_muN_B_over_kT']); vals=[math.exp(x*(m-5)) for m in range(-5,6)]; value=sum(m*v for m,v in zip(range(-5,6),vals))/(5*sum(vals));es.append(abs(value-float(row['P=<Iz>/(I*hbar)'])))
for row in scat:
 d=float(row['theta_deg']);x=math.radians(d);r=2-math.cos(x);m=math.sin(x)**2/(r+1/r-math.sin(x)**2); q=(1+m*m)/(1-m*m);ec.append(max(abs(m-float(row['analyzing_power_mu'])),abs(q-float(row['R_perp_over_parallel']))))
output={'spin_count':len(es),'spin_max_abs':max(es),'compton_count':len(ec),'compton_max_abs':max(ec),'hashes':{x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in [p/'ch50-spin-polarization.csv',p/'ch50-wushaknov-model.csv']}};Path('book/reviews/math-ch50-terra-numeric.json').write_text(json.dumps(output,indent=2));print(json.dumps(output,indent=2))
