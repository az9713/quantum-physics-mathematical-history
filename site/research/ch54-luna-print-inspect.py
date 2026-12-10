import fitz
from pathlib import Path
from PIL import Image,ImageDraw
path=Path('book/research/ch54-luna-print.pdf');doc=fitz.open(path);items=[];bounds=[]
for i,page in enumerate(doc):
 words=page.get_text('words')
 if words:
  bounds.append((i+1,min(w[0] for w in words),min(w[1] for w in words),max(w[2] for w in words),max(w[3] for w in words)))
 px=page.get_pixmap(matrix=fitz.Matrix(.32,.32),alpha=False); im=Image.frombytes('RGB',(px.width,px.height),px.samples)
 c=Image.new('RGB',(im.width,im.height+22),'white');c.paste(im,(0,22));ImageDraw.Draw(c).text((4,4),f'Page {i+1}',fill='black');items.append(c)
cols=4;w=max(i.width for i in items);h=max(i.height for i in items);sheet=Image.new('RGB',(w*cols,h*((len(items)+cols-1)//cols)),(220,220,220))
for i,im in enumerate(items):sheet.paste(im,((i%cols)*w,(i//cols)*h))
sheet.save('book/research/ch54-luna-print-contact.png')
print('pages',len(doc),'rect',doc[0].rect,'bounds',bounds)
print('characters',sum(len(p.get_text()) for p in doc),'links',sum(len(p.get_links()) for p in doc))
