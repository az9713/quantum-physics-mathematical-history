import fitz
from pathlib import Path
from PIL import Image, ImageOps, ImageDraw
p=Path('book/research/ch68-luna-print.pdf')
doc=fitz.open(p)
rows=[]; bounds=[]
for i,page in enumerate(doc):
    words=page.get_text('words')
    if words:
        xs=[w[0] for w in words]; ys=[w[1] for w in words]; xe=[w[2] for w in words]; ye=[w[3] for w in words]
        bounds.append((i+1,min(xs),min(ys),max(xe),max(ye)))
    pix=page.get_pixmap(matrix=fitz.Matrix(.32,.32),alpha=False)
    im=Image.frombytes('RGB',[pix.width,pix.height],pix.samples)
    canvas=Image.new('RGB',(im.width,im.height+24),'white'); canvas.paste(im,(0,24));
    ImageDraw.Draw(canvas).text((4,4),f'Page {i+1}',fill='black')
    rows.append(canvas)
cols=4; tw=max(x.width for x in rows); th=max(x.height for x in rows); sheet=Image.new('RGB',(cols*tw,((len(rows)+cols-1)//cols)*th),(220,220,220))
for i,im in enumerate(rows): sheet.paste(im,((i%cols)*tw,(i//cols)*th))
sheet.save('book/research/ch68-luna-print-contact.png')
print('pages',len(doc),'page_rect',doc[0].rect,'textbounds(first10)',bounds[:10])
print('extracted_chars',sum(len(p.get_text()) for p in doc),'links',sum(len(p.get_links()) for p in doc))
