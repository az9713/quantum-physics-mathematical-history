import math,re,json,hashlib,xml.etree.ElementTree as ET
import numpy as np
from scipy.integrate import quad
from pathlib import Path
p=Path('book/figures/ch46-threshold.svg');v=ET.parse(p);root=v.getroot();g=json.loads(Path('book/research/ch46-threshold-results.json').read_text(encoding='utf8'));path=next(e for e in root.iter() if e.get('stroke')=='#72d9b1'); pts=np.array([float(x) for x in re.findall(r'[-+]?\d*\.?\d+(?:[eE][-+]?\d+)?',path.get('d'))]).reshape(-1,2)
ref=[];yerr=[]
for row in g['actual_values']:
 x=row['Q_over_m']; f=lambda u:(u*(1-u))**2*x*x/(1+u*(1-u)*x*x)
 y=4/math.pi*quad(f,0,1,epsabs=1e-13)[0];ref.append([74+590*math.log(x/.1)/math.log(300),35+286*(.225-y)/.225]);yerr.append(abs(y-row['beta_over_alpha_squared']))
print('svg sha256',hashlib.sha256(p.read_bytes()).hexdigest());print('vertices',len(pts),'max coordinate error',np.max(abs(pts-np.array(ref))),'maximum integral error',max(yerr));print('asymptote',2/(3*math.pi))
