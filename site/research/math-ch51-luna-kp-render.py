import fitz
p=fitz.open('book/research/ch51-kallen-pauli1955.pdf')
for j in (4,5,6): p[j].get_pixmap(matrix=fitz.Matrix(1.25,1.25),alpha=False).save(f'book/research/math-ch51-luna-kp-pdf{j+1}.png')
