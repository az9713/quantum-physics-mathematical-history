import fitz
from pathlib import Path
d=fitz.open('book/research/ch54-luna-print.pdf')
for i in (7,8,9,10):
 p=d[i]; pix=p.get_pixmap(matrix=fitz.Matrix(1.4,1.4),alpha=False); pix.save(f'book/research/ch54-luna-print-p{i+1}.png')
