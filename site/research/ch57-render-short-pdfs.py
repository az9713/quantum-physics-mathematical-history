import fitz
from pathlib import Path
for fn in ['book/research/ch57-gellmann-pr92-833-original.pdf','book/research/ch57-gellmann-nuovocim-1956-original.pdf']:
 d=fitz.open(fn)
 for n,p in enumerate(d):
  p.get_pixmap(matrix=fitz.Matrix(1.5,1.5),alpha=False).save(f'book/research/ch57-inspect-{Path(fn).stem}-{n+1:02}.png')
