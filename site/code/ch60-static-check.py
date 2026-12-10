from html.parser import HTMLParser
from pathlib import Path
import re,hashlib,json
p=Path('book/chapters/ch60.html');s=p.read_text(encoding='utf-8')
class Parse(HTMLParser):
 def __init__(self):super().__init__();self.ids=[];self.local=[];self.anchors=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if a.get('id'):self.ids.append(a['id'])
  if a.get('href','').startswith('#'):self.anchors.append(a['href'][1:])
  for k in ('src','href'):
   u=a.get(k,'')
   if u and not (u.startswith(('http:','https:','#','data:','mailto:'))):self.local.append(u.split('#')[0])
a=Parse();a.feed(s)
missing=[x for x in a.local if not (p.parent/x).exists()]
math=re.findall(r'\\\((.*?)\\\)|\\\[(.*?)\\\]',s,re.S)
assert not missing,missing
assert len(a.ids)==len(set(a.ids))
assert not [x for x in a.anchors if x not in a.ids]
for t in math:
 v=t[0] or t[1]
 assert v.count('{')==v.count('}'),v[:120]
assert s.count('\\(')==s.count('\\)') and s.count('\\[')==s.count('\\]')
print(json.dumps({'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'math_fragments':len(math),'tagged_equations':re.findall(r'\\tag\{([^}]*)\}',s),'local_links':len(a.local),'missing':missing,'duplicate_ids':False,'status':'static only; no render or independent acceptance'},indent=2))

