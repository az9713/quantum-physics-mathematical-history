import fitz
from pathlib import Path
p=fitz.open('book/research/ch51-sudarshan-marshak1958.pdf')
for i in range(len(p)):
 pix=p[i].get_pixmap(matrix=fitz.Matrix(1.5,1.5),alpha=False)
 pix.save(f'book/research/math-ch51-luna-sm-page{i+1}.png')
print('pages',len(p))
