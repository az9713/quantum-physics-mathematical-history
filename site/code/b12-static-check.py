from pathlib import Path
import hashlib,json
from bs4 import BeautifulSoup
root=Path(__file__).resolve().parents[1]
target=root/'bridges/b12.html'
s=target.read_text(encoding='utf8'); soup=BeautifulSoup(s,'html.parser')
ids=[e['id'] for e in soup.select('[id]')]
broken=[]
for e in soup.select('[href],[src]'):
    link=e.get('href',e.get('src',''))
    if link.startswith(('http:','https:','mailto:')): continue
    path,_,anchor=link.partition('#'); dest=(target.parent/path).resolve() if path else target
    if not dest.exists() or (anchor and dest.suffix=='.html' and not BeautifulSoup(dest.read_text(encoding='utf8'),'html.parser').find(id=anchor)):broken.append(link)
report={'sha256':hashlib.sha256(target.read_bytes()).hexdigest(),'duplicate_ids':len(ids)-len(set(ids)), 'broken_local':broken,'math_delimiters':{x:s.count(x) for x in [r'\(',r'\)',r'\[',r'\]']}}
(root/'research/b12-static-check.json').write_text(json.dumps(report,indent=2),encoding='utf8')
print(json.dumps(report,indent=2))
