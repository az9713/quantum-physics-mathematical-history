from pathlib import Path
from bs4 import BeautifulSoup
import re
s=BeautifulSoup(Path('book/chapters/ch61.html').read_text(encoding='utf8'),'html.parser')
for node in s(['script','style']): node.decompose()
t=s.get_text(' ',strip=False)
t=re.sub(r'\\\[.*?\\\]|\\\(.*?\\\)', '', t, flags=re.S)
for m in re.finditer(r'\\[A-Za-z]+',t): print('raw:',repr(t[max(0,m.start()-50):m.end()+50]))
