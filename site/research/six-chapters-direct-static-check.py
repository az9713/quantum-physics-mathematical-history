"""Static checks only. Never render any of the five refused chapters."""
from pathlib import Path
from urllib.parse import urlsplit,unquote
from collections import Counter
import hashlib,json
from bs4 import BeautifulSoup
B=Path(__file__).resolve().parents[1]
cache={}
def parse(p):
 if p not in cache:cache[p]=BeautifulSoup(p.read_text(encoding='utf-8'),'html.parser')
 return cache[p]
rows=[]
for n in (43,44,46,55,60,61):
 p=B/f'chapters/ch{n}.html';doc=parse(p)
 ids=[t['id'] for t in doc.select('[id]')]
 assert len(ids)==len(set(ids)),(n,'duplicate IDs')
 checks=0
 for t in doc.select('[href],img[src],script[src]'):
  ref=t.get('href',t.get('src',''));u=urlsplit(ref)
  if u.scheme or u.netloc:continue
  target=(p.parent/unquote(u.path)).resolve() if u.path else p
  assert target.exists(),(n,ref)
  if u.fragment and target.suffix=='.html':
   assert parse(target).find(id=unquote(u.fragment)) is not None,(n,ref)
  checks+=1
 for pos in ('beginning','end'):
  nav=doc.find('nav',attrs={'aria-label':f'Chapter navigation, {pos}'})
  assert nav is not None
  assert nav.find('a',rel='prev')['href']==f'ch{n-1}.html'
  assert nav.find('a',rel='next')['href']==f'ch{n+1}.html'
 rows.append({'chapter':n,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),
  'words':len(doc.get_text(' ',strip=True).split()),'local_targets_checked':checks,
  'links_and_unique_ids':'PASS','previous_next_navigation':'PASS',
  'chapter_accepted':False,
  'reader_gate':'separate_exact_hash_report' if n==61 else 'blocked_prior_refusal_not_bypassed'})
bindings=json.loads((B/'research/ch61-causal-proof-bindings.json').read_text(encoding='utf-8'))
for d in bindings['documents']:
 assert hashlib.sha256((B/'research'/d['source']).read_bytes()).hexdigest()==d['sha256']
assert hashlib.sha256((B/'bridges/ch61-causal-proof.html').read_bytes()).hexdigest()==bindings['reader_sha256']
(B/'reviews/six-chapters-current-static-check.json').write_text(json.dumps(rows,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'chapters':len(rows),'local_targets':sum(x['local_targets_checked'] for x in rows),
 'proof_sources_bound':len(bindings['documents']),'result':'PASS'}))
