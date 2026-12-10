from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import hashlib,json,re
B=Path(__file__).resolve().parents[1];P=B/'chapters/ch35.html';s=P.read_text(encoding='utf-8')
class H(HTMLParser):
 def __init__(self):super().__init__();self.ids=[];self.links=[]
 def handle_starttag(self,t,a):
  d=dict(a)
  if 'id' in d:self.ids.append(d['id'])
  for k in ['href','src']:
   if k in d:self.links.append(d[k])
h=H();h.feed(s);assert len(set(h.ids))==len(h.ids);count=0
for x in h.links:
 u=urlsplit(x)
 if u.scheme or u.netloc:continue
 q=(P.parent/unquote(u.path)).resolve() if u.path else P;assert q.exists(),x
 if u.fragment and q.suffix=='.html':
  z=H();z.feed(q.read_text(encoding='utf-8'));assert unquote(u.fragment) in z.ids,x
 count+=1
clean=re.sub(r'<script\b[^>]*>.*?</script>','',s,flags=re.S);tags=list(map(int,re.findall(r'\\tag\{35\.(\d+)\}',clean)));assert tags==list(range(1,57))
out={'sha256':hashlib.sha256(P.read_bytes()).hexdigest(),'local_links':count,'unique_ids':len(h.ids),'equations':len(tags),'solutions':len(re.findall('<details',s)),'figures':len(re.findall('<figure',s))}
(B/'reviews/ch35-review-static-results.json').write_text(json.dumps(out,indent=2));print(out)
