import fitz
from pathlib import Path
specs=[('book/research/ch57-gellmann-nuovocim-1956-original.pdf',[4,5,6,7,8,17]),('book/research/ch57-gellmann-pr92-833-original.pdf',[0,1]),('book/research/ch57-gellmann-CTSL20-original.pdf',[0,1,2,3,8,9,26])]
for fn, pages in specs:
 d=fitz.open(fn); tag=Path(fn).stem.replace('ch57-','')
 for n in pages:
  d[n].get_pixmap(matrix=fitz.Matrix(1.7,1.7),alpha=False).save(f'book/research/ch57-view-{tag}-pdf{n+1:02}.png')
