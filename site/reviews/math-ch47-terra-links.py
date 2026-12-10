from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit,unquote
from collections import Counter
class P(HTMLParser):
 def __init__(self): super().__init__();self.ids=[];self.href=[]
 def handle_starttag(self,t,a):
  d=dict(a)
  if 'id' in d:self.ids.append(d['id'])
  for k in ('href','src'):
   if k in d:self.href.append(d[k])
p=Path('book/chapters/ch47.html');h=P();h.feed(p.read_text(encoding='utf-8')); bad=[]
for s in h.href:
 u=urlsplit(s)
 if u.scheme or s.startswith('//'):continue
 target=(p.parent/unquote(u.path)).resolve() if u.path else p.resolve()
 if not target.exists():bad.append((s,'missing file'));continue
 if u.fragment and target==p.resolve() and u.fragment not in h.ids:bad.append((s,'missing fragment'))
print('duplicate ids',[(k,v) for k,v in Counter(h.ids).items() if v>1]);print('bad local links',bad);print('ids',len(h.ids),'links/assets',len(h.href))
