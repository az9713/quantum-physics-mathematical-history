from pathlib import Path
import re,csv,hashlib
root=Path('book');s=(root/'chapters/ch43.html').read_text(encoding='utf-8')
entries=[]
for m in re.finditer(r'\\\[(.*?)\\\]',s,re.S):
 expr=m.group(1);tag=re.search(r'\\tag\{43\.(\d+)\}',expr)
 if tag:
  before=s[:m.start()];heads=list(re.finditer(r'<h[23][^>]*>(.*?)</h[23]>',before,re.S));h=re.sub('<[^>]*>','',heads[-1].group(1)) if heads else ''
  entries.append([f'43.{tag.group(1)}',h,' '.join(expr.split()),'author draft','independent review pending'])
assert [int(r[0].split('.')[1]) for r in entries]==list(range(1,44))
p=root/'research/ch43-equation-ledger.csv'
with p.open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['id','section','latex','author_status','review_status']);w.writerows(entries)
print('numbered entries',len(entries),'chapter_sha256',hashlib.sha256((root/'chapters/ch43.html').read_bytes()).hexdigest())
