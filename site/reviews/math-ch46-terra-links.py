from bs4 import BeautifulSoup
from pathlib import Path
from urllib.parse import urlsplit,unquote
from hashlib import sha256
p=Path('book/chapters/ch46.html').resolve();s=BeautifulSoup(p.read_text(encoding='utf8'),'html.parser'); ids=[e['id'] for e in s.select('[id]')];bad=[];n=0
for a in s.select('[href],[src]'):
 u=urlsplit(a.get('href') or a.get('src'))
 if u.scheme or u.netloc:continue
 n+=1;t=(p.parent/unquote(u.path)).resolve() if u.path else p
 if not t.exists() or (u.fragment and t.suffix=='.html' and not BeautifulSoup(t.read_text(encoding='utf8'),'html.parser').find(id=unquote(u.fragment))):bad.append(u.geturl())
print('sha256',sha256(p.read_bytes()).hexdigest(),'references',n,'broken',bad,'duplicate ids',sorted({i for i in ids if ids.count(i)>1}))
