import fitz,pathlib
r=pathlib.Path('book/research')
for f in r.glob('ch19-*.pdf'):
 d=fitz.open(f);print(f.name,len(d))
 (r/(f.stem+'.txt')).write_text('\n'.join(p.get_text() for p in d),encoding='utf-8')
 for i in (range(len(d)) if len(d)<25 else [3]):
  d[i].get_pixmap(matrix=fitz.Matrix(1.3,1.3)).save(str(r/(f.stem+'-p'+str(i+1)+'.png')))
