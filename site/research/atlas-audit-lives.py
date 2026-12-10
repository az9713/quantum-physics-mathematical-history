from pathlib import Path
from bs4 import BeautifulSoup
import re, hashlib
names=('einstein','bohr','born','dirac','fermi','heisenberg','pauli','schrodinger','rutherford','planck','bose')
rx=re.compile(r'Einstein|Bohr|Born|Heisenberg|Jordan|Dirac|Pauli|Bose|Fermi|Rutherford|Planck|Schr.dinger|Grossmann|Minkowski|correspon|friend|coauthor',re.I)
out=[]
for n in names:
    f=Path(f'book/lives/{n}.html'); data=f.read_bytes(); soup=BeautifulSoup(data,'html.parser')
    paras=[p.get_text(' ',strip=True) for p in soup.select('main p') if rx.search(p.get_text(' ',strip=True))]
    out.append(f'## {n}: sha256 {hashlib.sha256(data).hexdigest()}\n'+'\n'.join(paras))
Path('book/research/atlas-audit-life-excerpts.txt').write_text('\n\n'.join(out),encoding='utf8')
print('portraits',len(names),'paragraphs',sum(x.count('\n') for x in out))
