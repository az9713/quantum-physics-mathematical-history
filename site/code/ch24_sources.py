"""Retain C24 source downloads and exact access metadata; no manuscript prose."""
from pathlib import Path
import requests, hashlib, json, datetime, xml.etree.ElementTree as ET
BASE=Path(__file__).resolve().parents[1]
OUT=BASE/'research'
URLS={
 'everett1957':'https://www.informationphilosopher.com/solutions/scientists/everett/Relative_State.pdf',
 'bohm1952i':'https://cqi.inf.usi.ch/qic/bohm1.pdf',
 'bohm1952ii':'https://cqi.inf.usi.ch/qic/bohm2.pdf',
 'solvay1927':'https://solvayinstitutes.be/wp-content/uploads/2025/10/Proceedings-Physics-1927.pdf',
 'heisenberg1927':'https://fisicafundamental.net/relicario/doc/Heisenberg1927.pdf',
 'debroglie1927jan':'https://fondationlouisdebroglie.org/LDB-oeuvres/LDB-oeuvres-a/TAP1927_31Jan.pdf',
 'debroglie1926july':'https://fondationlouisdebroglie.org/LDB-oeuvres/LDB-oeuvres-a/TAP1926_19Jul.pdf',
 'bohm1951manuscript-study':'https://arxiv.org/pdf/2103.00576',
}
records=[]
for key,url in URLS.items():
 p=OUT/f'ch24-source-{key}.pdf'
 try:
  if p.exists() and p.read_bytes().startswith(b'%PDF'): data=p.read_bytes(); status='retained'
  else:
   r=requests.get(url,timeout=60); r.raise_for_status(); data=r.content
   if not data.startswith(b'%PDF'): raise ValueError(f'not PDF: {r.headers.get("content-type")}')
   p.write_bytes(data); status='downloaded'
  rec={'id':key,'url':url,'file':str(p.relative_to(BASE)), 'sha256':hashlib.sha256(data).hexdigest(),'bytes':len(data),'access':status,'images_viewed':[]}
 except Exception as e: rec={'id':key,'url':url,'access_error':str(e)}
 records.append(rec); print(key,rec.get('bytes',rec.get('access_error')))
r=requests.get('https://gdz.sub.uni-goettingen.de/mets/PPN379400774.xml',timeout=60)
r.raise_for_status(); (OUT/'ch24-source-vonneumann1932-mets.xml').write_bytes(r.content)
root=ET.fromstring(r.content)
for e in root.iter():
 if e.tag.endswith('div') and ('Meß' in e.get('LABEL','') or 'Mess' in e.get('LABEL','') or 'Zusammengesetzte' in e.get('LABEL','')):
  print('GDZ',e.attrib)
(OUT/'ch24-source-acquisition.json').write_text(json.dumps({'access_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'records':records},indent=2),encoding='utf8')
