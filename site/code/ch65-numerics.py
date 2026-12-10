import math,json
from pathlib import Path
m,F=140.,92.
r={'units':'MeV; illustrative not experimental fit','m':m,'F':F,'a00':7*m*m/(32*math.pi*F*F),'a02':-m*m/(16*math.pi*F*F),'a11':m*m/(24*math.pi*F*F)}
Path('book/research/ch65-numerics.json').write_text(json.dumps(r,indent=2),encoding='utf8');print(json.dumps(r,indent=2))
