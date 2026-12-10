from pathlib import Path
from bs4 import BeautifulSoup
import hashlib,json,difflib
base=Path('book'); ids=['planck','einstein','rutherford','bohr','bose','de_broglie']
out={'live_sha256':{i:hashlib.sha256((base/'lives'/f'{i}.html').read_bytes()).hexdigest() for i in ids}}
p=base/'research/life-debroglie-pre-status-251426e459567a92.html';q=base/'lives/de_broglie.html'
out['debroglie_predecessor_sha256']=hashlib.sha256(p.read_bytes()).hexdigest();a=BeautifulSoup(p.read_text(encoding='utf-8'),'html.parser');b=BeautifulSoup(q.read_text(encoding='utf-8'),'html.parser')
for s in (a,b):
 for f in s.find_all('footer'):f.decompose()
out['debroglie_outside_footer_equal']=str(a)==str(b)
out['debroglie_diff']=''.join(difflib.unified_diff(p.read_text(encoding='utf-8').splitlines(True),q.read_text(encoding='utf-8').splitlines(True)))
s=BeautifulSoup((base/'lives/bose.html').read_text(encoding='utf-8'),'html.parser');events=json.loads((base/'research/life-bose-events.json').read_text(encoding='utf-8'))['events'];out['bose_ledger_event_count']=len(events);out['bose_mismatches']=[e['id'] for e in events if not s.find(id=e['id']) or s.find(id=e['id']).get_text(' ',strip=True)!=e['claim']]
(base/'reviews/life-legacy-bindings-terra-check.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k:v for k,v in out.items() if k!='debroglie_diff'},indent=2))
