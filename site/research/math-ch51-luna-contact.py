from PIL import Image,ImageOps,ImageDraw
import fitz
pdf=fitz.open('book/research/math-ch51-luna-print.pdf')
thumbs=[]
for i,p in enumerate(pdf):
 pix=p.get_pixmap(matrix=fitz.Matrix(.25,.25),alpha=False)
 im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
 im.thumbnail((250,350))
 canvas=Image.new('RGB',(260,370),'white');canvas.paste(im,((260-im.width)//2,10));ImageDraw.Draw(canvas).text((6,350),f'page {i+1}',fill='black');thumbs.append(canvas)
out=Image.new('RGB',(260*5,370*((len(thumbs)+4)//5)),(220,220,220))
for i,im in enumerate(thumbs):out.paste(im,((i%5)*260,(i//5)*370))
out.save('book/research/math-ch51-luna-print-contact.png')
