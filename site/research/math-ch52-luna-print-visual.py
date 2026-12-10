import fitz
from PIL import Image, ImageOps, ImageDraw
from pathlib import Path
pdf=fitz.open(r'book/research/math-ch52-luna-print.pdf')
out=Path('book/research')
thumbs=[]
for i in [0,1,3,5,7,8]:
 page=pdf[i]
 pix=page.get_pixmap(matrix=fitz.Matrix(.55,.55),alpha=False)
 im=Image.frombytes('RGB',[pix.width,pix.height],pix.samples)
 im.save(out/f'math-ch52-luna-print-{i+1}.png')
 im.thumbnail((500,700))
 canvas=Image.new('RGB',(520,740),'#b7bdc4');canvas.paste(im,((520-im.width)//2,25))
 ImageDraw.Draw(canvas).text((12,5),f'PDF page {i+1}',fill='black')
 thumbs.append(canvas)
sheet=Image.new('RGB',(1040,2220),'white')
for j,im in enumerate(thumbs):sheet.paste(im,((j%2)*520,(j//2)*740))
sheet.save(out/'math-ch52-luna-print-contact.png')
print('pages rendered',len(pdf),'selected pages', [1,2,4,6,8,9])
