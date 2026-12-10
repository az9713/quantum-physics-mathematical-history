"""Record parent revisions without erasing the original author freezes."""
from pathlib import Path
import json,hashlib
from bs4 import BeautifulSoup
B=Path(__file__).resolve().parents[1]
def load(p):return json.loads(p.read_text(encoding='utf-8'))
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
h=sha(B/'chapters/ch22.html');assert h.startswith('03ae5896')
p=B/'research/ch22-freeze-manifest.json';d=load(p)
d.setdefault('original_author_html_sha256',d['html_sha256'])
d['html_sha256']=h
d['parent_revision']={'scope':'Parent additions and source chronology precision; original author freeze preserved','mathematics_review':'reviews/ch22-mathematics.md final recheck at actual03ae5896...','history_review':'reviews/ch22-history.md actual03ae5896...','presentation':'research/ch22-presentation-check.json rerun at727MathJax expressions,1440/390,local links and print solution restoration'}
for a in d['artifacts']:
 p0=B/a['path'].replace('\\','/')
 if p0.exists():a.update(bytes=p0.stat().st_size,sha256=sha(p0))
save(p,d)
p=B/'research/ch22-ledger.json';d=load(p)
d['status']='bounded independent mathematics and history passes; original corpus remains open'
d['parent_revision']={'html_sha256':h,'added_anchor':'dirac-original-observables','scope':'Original Dirac667–670 observable restriction, formal CCR contradiction with concrete Schwartz example; symmetric/antisymmetric closures; explicit N>=3 nonselected sector example; Fermi/Heisenberg original issue-closure distinctions','source_limit':'Issue closure is not evidence of delivery or actual public availability'}
for r in d['results']:
 r['math_review']='bounded pass for actual manuscript; see reviews/ch22-mathematics.md'
 r['history_review']='bounded pass for actual attribution scope; see reviews/ch22-history.md'
 r['acceptance']='selected-scope independent passes; not full scientist-corpus acceptance'
d['freeze']['html_sha256']=h;d['freeze']['original_author_html_sha256']='0bfa8c90ce7dcc278b9561e24a7b26440c2c551ead2110438608c8887ac9664f'
d['freeze']['rendered_math_count']=727
d['freeze']['independent_acceptance']='bounded mathematics/history passes recorded separately; corpus obligations open'
save(p,d)
p=B/'research/ch22-source-ledger.json';d=load(p)
d['parent_source_addendum']={'html_sha256':h,'Dirac1926':'pp667–670 actual original observable block: row-equality choice on667, closure667–669 and empirical electron selection670, independently reviewed','Fermi1926':'Vol36 contents VII, issues11–12 closed11May1926; presentation7Feb distinct from public release','Heisenberg1926':'Vol38 contentsV, issues6–7 closed10Aug1926, received11June; issue closure not delivery'}
save(p,d)
p=B/'research/ch25-parent-repairs.md';s=p.read_text(encoding='utf-8')
if '91bf7fa11899' not in s:
 s+='\n## Final hypothesis repair and independent rechecks\n\nActual final HTML SHA256:91bf7fa1189951fa36eba110e6158f3e17b665225f1aaa3bc34a4096d2cb3719.\n\nSolution25.6 now explicitly assumes a positive continuous candidate escape function and continuous intensity on the compact interval. Its proof states the positive minimum m, finite maximum M and finite Imax bound, establishing the needed denominator and uniform estimates. This is a second repair after the first peak-positivity correction. Both mathematical and historical reviewers actually rechecked the saved final manuscript; see reviews/ch25-mathematics.md and ch25-history.md. Original author freeze remains unchanged as provenance, not the current HTML hash.\n'
 p.write_text(s,encoding='utf-8')
p=B/'research/document-images.json';d=load(p);r=load(B/'research/p00-huygens-document.json')
d['images']=[x for x in d['images'] if x.get('id')!=r['id']]+[r]
d['status']='Verified-provenance document images; individual independent review states retained; wider image research remains open'
save(p,d)
p=B/'research/p00-source-events.json';soup=BeautifulSoup((B/'prologue.html').read_text(encoding='utf-8'),'html.parser')
d={'document':'P00','scope':'Seven brief classical background portraits per user scope; no complete classical scientific corpus/proofs claimed','historical_text_reviewed_sha256':'e20348e4e23a06572e8f58e3653f91775f315a535fc909b683ec84acd9fc6143','current_sha256':sha(B/'prologue.html'),'postreview_delta':'One authentic1690title-page facsimile and factual caption added; separate image review pending','events':[{'id':x['id'],'text':x.get_text(' ',strip=True),'source_anchors':[a['href'] for a in x.select('a[href]')]} for x in soup.select('p[id^="P00-"]')],'references':[{'id':x['id'],'note':x.get_text(' ',strip=True)} for x in soup.select('ol.references>li[id]')],'document_image':'research/p00-huygens-document.json','reviews':['reviews/p00-history.md','reviews/p00-history-review-claim-map.md']}
save(p,d)
p=B/'research/life-bose-events.json';d=load(p)
d['parent_editorial_revision']={'current_html_sha256':sha(B/'lives/bose.html'),'reviewed_historical_body_sha256':'31f2febd0a5f112fd65ee9a029ee83491d7bcfe5aa05b717e2413dfef675c0db','delta':'Status/review link/footer only after independently accepted historical body; no historical claim changed','presentation_rerun':'reviews/root-reader-integration.json'}
save(p,d)
print('Parent provenance refreshed; original author freezes retained.')
