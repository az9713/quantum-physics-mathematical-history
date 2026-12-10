import json,math,sys
from pathlib import Path
out={'model':'independent Poisson count ratio, first-order delta method; raw counts only','python':sys.version,'runs':[]}
for label,n,d in [('neutrino',102,428),('antineutrino',64,148)]:
 r=n/d;se=r*math.sqrt(1/n+1/d)
 out['runs'].append({'run':label,'candidates':n,'charged_events':d,'ratio':r,'delta_standard_error':se})
Path('book/research/ch60-raw-ratios.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps(out,indent=2))
