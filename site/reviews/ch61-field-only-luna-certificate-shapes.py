from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[1]/'research'/'ch61-field-only-terra-freeze'
FILES=['ch61-terra-puregauge-s-map-certificate.json','ch61-terra-puregauge-h1-certificate.json','ch61-terra-mixed-h0-certificate.json','ch61-terra-mixed-h1-certificate.json']
for name in FILES:
 d=json.loads((ROOT/name).read_text(encoding='utf8'))
 print(name)
 for key,value in d.items():
  if isinstance(value,list):
   sh=[];x=value
   while isinstance(x,list):sh.append(len(x));x=x[0] if x else None
   print(' ',key,sh,'sample',repr(value[:1])[:200])
  elif key in {'rank','D0_rank','D1_rank','combined_rank','relative_quotient_dimension','relative_cocycle_projection_dimension','gamma1_rank','D2_rank','closed_projection_dim','exact_plus_divergence_rank','quotient_dim'}:print(' ',key,value)
