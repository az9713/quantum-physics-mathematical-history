import json
from pathlib import Path
from bs4 import BeautifulSoup
from urllib.parse import urlsplit,unquote
from collections import Counter
root=Path('book'); p=root/'lives/de_broglie.html'; s=BeautifulSoup(p.read_text(encoding='utf8'),'html.parser');ids=[t.get('id') for t in s.select('[id]')];bad=[]
for t in s.select('[href],[src]'):
 for a in ('href','src'):
  if not t.has_attr(a):continue
  u=urlsplit(t[a]);
  if u.scheme or t[a].startswith('//'):continue
  q=(p.parent/unquote(u.path)).resolve() if u.path else p.resolve()
  if not q.exists() or (q==p.resolve() and u.fragment and u.fragment not in ids):bad.append(t[a])
ledgers={k:json.loads((root/f'research/life-debroglie-{k}-ledger.json').read_text(encoding='utf8')) for k in ['claim','event','source','relationship']}
claims=ledgers['claim']['claims']; events=ledgers['event']['events']; lf={t['id'] for t in s.select('p[id^="LDB"]')}; print('LDB',len(lf),'claims',len(claims),'events',len(events));print('LJ missing ledger',sorted(lf-{x['id'] for x in claims}));print('ledger unmatched',sorted({x['id'] for x in claims}-lf));print('event coverage',len({x.get('linked_claim') for x in events}&lf));print('dup IDs',[(k,v) for k,v in Counter(ids).items() if v>1]);print('bad links',bad);print('sources',len(ledgers['source'].get('sources',[])),'relationships',len(ledgers['relationship'].get('relationships',[])))
