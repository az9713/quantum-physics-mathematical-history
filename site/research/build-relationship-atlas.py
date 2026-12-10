"""Build a fully offline HTML atlas from its separately verified evidence dataset."""
from pathlib import Path
import json,hashlib
B=Path(__file__).resolve().parents[1]
src=B/'research/relationship-atlas-verified-edges.json'
d=json.loads(src.read_text(encoding='utf-8-sig'))
assert len(d['nodes'])==41,('roster',len(d['nodes']))
ids=[n['id'] for n in d['nodes']];assert len(set(ids))==len(ids)
edgeids=[]
for e in d['edges']:
 assert e['source'] in ids and e['target'] in ids,e
 assert e['source']!=e['target']
 assert e.get('evidence'),e
 edgeids.append(e['id'])
assert len(set(edgeids))==len(edgeids)
raw=json.dumps(d,ensure_ascii=False,indent=2)
template=(B/'research/scientist-relationships-template.html').read_text(encoding='utf-8')
assert template.count('__ATLAS_DATA__')==1
out=template.replace('__ATLAS_DATA__',raw.replace('<','\\u003c'))
p=B/'scientist-relationships.html';p.write_text(out,encoding='utf-8')
(B/'relationships-data.json').write_text(raw+'\n',encoding='utf-8')
report={'nodes':len(ids),'relationships':len(edgeids),'source_data_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'html_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'html':'scientist-relationships.html','data':'relationships-data.json','scope':'Selected evidence-backed relationships, not an exhaustive social graph or proof of historical causation.'}
(B/'research/relationship-atlas-build.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report))
