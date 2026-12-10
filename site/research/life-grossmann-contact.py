import fitz
from PIL import Image, ImageDraw
p = 'book/research/life-grossmann-entwurf-1913.pdf'
d = fitz.open(p)
thumbs=[]
for i in range(45):
    pix=d[i].get_pixmap(matrix=fitz.Matrix(.35,.35),alpha=False)
    im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
    im.thumbnail((160,220))
    thumbs.append((i+1,im))
out=Image.new('RGB',(850,2250),'white')
dr=ImageDraw.Draw(out)
for n,(i,im) in enumerate(thumbs):
    x=(n%5)*170; y=(n//5)*250
    out.paste(im,(x,y+20)); dr.text((x+5,y+2),f'PDF {i}',fill='black')
out.save('book/research/life-grossmann-entwurf-contact.png')
