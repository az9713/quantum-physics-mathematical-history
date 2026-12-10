import csv,collections
p='book/research/ch57-weight-data.csv'
with open(p,encoding='utf8',newline='') as f: rows=list(csv.DictReader(f))
for r in rows:
 i=float(r['I3']); y=float(r['Y']); q=float(r['Q_over_e'])
 assert q == i + y/2,(r,i+y/2)
print('All',len(rows),'charge values equal I3+Y/2')
for name in sorted({r['multiplet'] for r in rows}):
 z=[r for r in rows if r['multiplet']==name]
 print(name, len(z), dict(sorted(collections.Counter(r['Y'] for r in z).items())))
