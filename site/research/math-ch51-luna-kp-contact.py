from PIL import Image,ImageDraw
import fitz
p=fitz.open('book/research/ch51-kallen-pauli1955.pdf'); thumbs=[]
for i in range(len(p)):
 pix=p[i].get_pixmap(matrix=fitz.Matrix(.2,.2),alpha=False)
 im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples); im.thumbnail((150,220))
 c=Image.new('RGB',(160,240),'white');c.paste(im,((160-im.width)//2,4));ImageDraw.Draw(c).text((4,224),f'pdf page {i+1}',fill='black');thumbs.append(c)
out=Image.new('RGB',(160*7,240*((len(thumbs)+6)//7)),(220,220,220))
for i,im in enumerate(thumbs):out.paste(im,((i%7)*160,(i//7)*240))
out.save('book/research/math-ch51-luna-kp-contact.png')
