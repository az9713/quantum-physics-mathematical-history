from pathlib import Path
from bs4 import BeautifulSoup
from collections import Counter
from urllib.parse import urlsplit,unquote
import json,sys
p=Path('book/bridges/b03.html').resolve();s=BeautifulSoup(p.read_text(encoding='utf8'),'html.parser');ids=[e['id'] for e in s.select('[id]')];bad=[]
for e in s.select('[href],[src]'):
 for key in ['href','src']:
  if not e.has_attr(key):continue
  u=urlsplit(e[key]);
  if u.scheme or e[key].startswith('//'):continue
  t=(p.parent/unquote(u.path)).resolve() if u.path else p
  if not t.exists() or (t==p and u.fragment and u.fragment not in ids):bad.append(e[key])
out={'duplicate_ids':[x for x,n in Counter(ids).items() if n>1],'broken_local_links':bad,'ids':len(ids)};print(json.dumps(out,indent=2));Path('book/research/b03-links-check.json').write_text(json.dumps(out,indent=2))
