from pathlib import Path
from html.parser import HTMLParser
from collections import Counter
import hashlib,re,json
p=Path('book/chapters/ch47-s01.html'); raw=p.read_bytes(); s=raw.decode('utf-8'); errors=[]
class P(HTMLParser):
 def __init__(self): super().__init__(); self.ids=[]; self.links=[]
 def handle_starttag(self,t,a):
  d=dict(a)
  if 'id' in d:self.ids.append(d['id'])
  for k in ('href','src'):
   if k in d:self.links.append(d[k])
h=P();h.feed(s); dup=[k for k,v in Counter(h.ids).items() if v>1]
for link in h.links:
 if link.startswith('#') and link[1:] not in h.ids:errors.append('missing anchor '+link)
 elif not link.startswith(('#','http:','https:','mailto:')) and not (p.parent/link.split('#')[0]).exists():errors.append('missing file '+link)
for left,right in [(r'\(',r'\)'),(r'\[',r'\]')]:
 if s.count(left)!=s.count(right):errors.append('unbalanced '+left)
for m in re.findall(r'\\(?:\(|\[)(.*?)\\(?:\)|\])',s,re.S):
 if m.count('{')!=m.count('}'): errors.append('unbalanced braces '+m[:50])
if dup:errors.append('duplicate IDs '+str(dup))
out={'sha256':hashlib.sha256(raw).hexdigest(),'ids':len(h.ids),'links':len(h.links),'math_fragments':s.count(r'\(')+s.count(r'\['),'tagged_equations':len(re.findall(r'\\tag\{',s)),'errors':errors};Path('book/research/ch47-s01-static-results.json').write_text(json.dumps(out,indent=2)); print(json.dumps(out,indent=2));raise SystemExit(bool(errors))

