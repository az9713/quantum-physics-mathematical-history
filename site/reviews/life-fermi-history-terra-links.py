from pathlib import Path
from bs4 import BeautifulSoup
from urllib.parse import urlsplit,unquote
import json,hashlib
p=Path('book/lives/fermi.html').resolve();s=BeautifulSoup(p.read_text(encoding='utf8'),'html.parser');bad=[];n=0;dups=[]
ids=[x['id'] for x in s.select('[id]')];dups=sorted({i for i in ids if ids.count(i)>1})
for a in s.select('[href],[src]'):
 u=urlsplit(a.get('href') or a.get('src'))
 if u.scheme or u.netloc:continue
 target=(p.parent/unquote(u.path)).resolve() if u.path else p;n+=1
 if not target.exists():bad.append(u.geturl());continue
 if u.fragment and target.suffix=='.html' and not BeautifulSoup(target.read_text(encoding='utf8'),'html.parser').find(id=unquote(u.fragment)):bad.append(u.geturl())
print(json.dumps({'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'local_refs':n,'broken':bad,'duplicate_ids':dups,'images':[str(x) for x in s.select('img')],'events':len(s.select('[id^="LF"]'))},indent=2))
