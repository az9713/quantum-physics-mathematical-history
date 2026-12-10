import fitz
p=fitz.open('book/research/math-ch51-luna-print.pdf')[-1]
p.get_pixmap(matrix=fitz.Matrix(1.25,1.25),alpha=False).save('book/research/math-ch51-luna-print-last.png')
