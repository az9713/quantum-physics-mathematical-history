"""Static C43 check only: no browser, server, PDF generation or live render."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import re, json,hashlib
root=Path(__file__).resolve().parents[1];p=root/'chapters/ch43.html';s=p.read_text(encoding='utf-8-sig')
class P(HTMLParser):
 def __init__(self):super().__init__();self.ids=[];self.links=[]
 def handle_starttag(self,t,a):
  a=dict(a)
  if 'id' in a:self.ids.append(a['id'])
  self.links.extend(a[k] for k in ('href','src') if k in a)
a=P();a.feed(s);assert len(a.ids)==len(set(a.ids))
assert s.count(r'\(')==s.count(r'\)') and s.count(r'\[')==s.count(r'\]')
parts=re.findall(r'\\\((.*?)\\\)|\\\[(.*?)\\\]',re.sub(r'<script\b[^>]*>.*?</script>','',s,flags=re.S),re.S)
for inline,display in parts:
 x=inline or display;assert x.count('{')==x.count('}') and '<' not in x and '>' not in x
nums=list(map(int,re.findall(r'\\tag\{43\.(\d+)\}',s)));assert nums==list(range(1,44))
for link in a.links:
 u=urlsplit(link)
 if u.scheme or u.netloc:continue
 q=(p.parent/unquote(u.path)).resolve() if u.path else p
 assert q.exists(),link
 if u.fragment and q.suffix=='.html':
  parser=P();parser.feed(q.read_text(encoding='utf-8-sig'));assert unquote(u.fragment) in parser.ids,link
result={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'tagged_equations':len(nums),'math_segments':len(parts),'links':len(a.links),'duplicate_ids':False,'status':'static only; no claim of current live rendering or review acceptance'}
(root/'research/ch43-static-check.json').write_text(json.dumps(result,indent=2),encoding='utf-8');print(json.dumps(result,indent=2))
