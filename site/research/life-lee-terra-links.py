from pathlib import Path
from urllib.parse import urlsplit,unquote
from bs4 import BeautifulSoup
p=Path('book/lives/lee.html').resolve();doc=BeautifulSoup(p.read_text(encoding='utf-8'),'html.parser');bad=[];n=0
for a in doc.select('a[href]'):
 h=a['href'];u=urlsplit(h)
 if u.scheme or u.netloc:continue
 target=(p.parent/unquote(u.path)).resolve() if u.path else p;n+=1
 if not target.is_file():bad.append((h,'file'));continue
 if u.fragment:
  d=doc if target==p else BeautifulSoup(target.read_text(encoding='utf-8'),'html.parser')
  if not d.find(id=unquote(u.fragment)):bad.append((h,'fragment'))
print('local links and fragments',n,'unresolved',bad)
