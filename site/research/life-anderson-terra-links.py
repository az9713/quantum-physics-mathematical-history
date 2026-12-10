from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
class P(HTMLParser):
 def __init__(self):super().__init__();self.href=[];self.ids=set()
 def handle_starttag(self,t,a):
  d=dict(a)
  if 'id' in d:self.ids.add(d['id'])
  if 'href' in d:self.href.append(d['href'])
f=Path('book/lives/carl_anderson.html');p=P();p.feed(f.read_text(encoding='utf8'));bad=[];local=[]
for href in p.href:
 u=urlsplit(href)
 if u.scheme or u.netloc:continue
 path=(f.parent/unquote(u.path)).resolve() if u.path else f.resolve();local.append(href)
 if not path.exists():bad.append((href,'missing path'));continue
 if u.fragment:
  target=P();target.feed(path.read_text(encoding='utf8'))
  if unquote(u.fragment) not in target.ids:bad.append((href,'missing fragment'))
print('local links',len(local),'bad',bad)
