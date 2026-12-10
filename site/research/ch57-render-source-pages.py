import fitz
from pathlib import Path
specs=[
 ('book/research/ch57-gellmann-CTSL20-original.pdf',[8,9,10,26,27]),
 ('book/research/ch57-gellmann-nuovocim-1956-original.pdf',[1,2,3,4,9,18,19]),
 ('book/research/ch57-gellmann-pr92-833-original.pdf',[0,1]),
]
for fn, pages in specs:
 d=fitz.open(fn)
 tag=Path(fn).stem.replace('ch57-gellmann-','')
 for n in pages:
  d[n].get_pixmap(matrix=fitz.Matrix(1.7,1.7),alpha=False).save(f'book/research/ch57-page-{tag}-{n+1:02}.png')
