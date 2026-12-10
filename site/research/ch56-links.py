from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
class Links(HTMLParser):
 def __init__(self): super().__init__(); self.hrefs=[]
 def handle_starttag(self,t,attrs):
  for k,v in attrs:
   if k in ('href','src') and v:self.hrefs.append(v)
p=Path('book/chapters/ch56.html'); h=Links();h.feed(p.read_text(encoding='utf8')); broken=[]
for link in h.hrefs:
 u=urlsplit(link)
 if not u.scheme and not u.netloc and u.path:
  f=(p.parent/unquote(u.path)).resolve()
  if not f.exists():broken.append(link)
print('local path targets:',sum(not urlsplit(v).scheme and bool(urlsplit(v).path) for v in h.hrefs))
print('broken:',broken)




