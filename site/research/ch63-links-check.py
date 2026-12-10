from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
class P(HTMLParser):
 def __init__(self): super().__init__(); self.links=[]; self.ids=set()
 def handle_starttag(self,tag,attrs):
  d=dict(attrs)
  if 'id' in d:self.ids.add(d['id'])
  for k in ('href','src'):
   if k in d:self.links.append(d[k])
p=P(); p.feed(Path('book/chapters/ch63.html').read_text(encoding='utf8'))
missing=[]
for v in p.links:
 u=urlsplit(v)
 if u.scheme or u.netloc: continue
 path=Path('book/chapters')/unquote(u.path) if u.path else Path('book/chapters/ch63.html')
 if not path.exists() or (not u.path and u.fragment and u.fragment not in p.ids):missing.append(v)
print('Local links/assets:',len([x for x in p.links if not urlsplit(x).scheme]),'missing:',missing)
assert not missing

