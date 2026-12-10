"""Reproduce C42 additional public-source acquisition; preserve existing masters.
Original pages and archive covers are separate in the inspection ledger.
"""
from pathlib import Path
import hashlib,json,requests
R=Path(__file__).resolve().parents[1];S=R/'research/ch42-sources'
jobs=[('pw1934-original.pdf','https://www.e-periodica.ch/download/hpa-001:1934:7::1034/pdf?bot=1'),('dirac1927-radiation-original.pdf','https://personal.lse.ac.uk/ROBERT49/teaching/partiii/2020-2021/pdf/DiracQmThyEmissAbsptnRadiatnPRSA1927.pdf')]
out=[]
for name,url in jobs:
 p=S/name
 if not p.exists():
  response=requests.get(url,timeout=55);response.raise_for_status()
  if not response.content.startswith(b'%PDF'):raise ValueError('Not PDF: '+url)
  p.write_bytes(response.content)
 out.append({'file':str(p.relative_to(R)),'url':url,'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'existing_preserved':True,'inspection':'Only pages explicitly listed in ch42-source-ledger.json count as viewed.'})
out.extend([{'source':'PW advertised base PDF link','url':'https://www.e-periodica.ch/download/hpa-001:1934:7::1034/pdf','observed_status':200,'observed_type':'HTML deferred-download interstitial, not PDF; its explicit bot link used above'},{'source':'Proca1936','url':'https://doi.org/10.1051/jphysrad:0193600708034700','observed_status':403,'status':'Original technical text unavailable; no original inspection claimed'},{'source':'Proca legacy PDF','url':'https://jphysrad.journaldephysique.org/articles/jphysrad/pdf/1936/08/jphysrad_1936__7_8_347_0.pdf','observed_status':403}])
(R/'research/ch42-additional-acquisition.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
print(json.dumps(out,indent=2))
