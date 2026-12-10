from pathlib import Path
import hashlib, json
import fitz
from PIL import Image, ImageDraw

root = Path(__file__).resolve().parents[1]
doc = fitz.open(root/'research/ch70-print-check.pdf')
pages = []
thumbs = []
all_text = ''
for i, page in enumerate(doc):
    words = page.get_text('words')
    all_text += page.get_text()
    b = fitz.Rect(words[0][:4]) if words else fitz.Rect()
    for word in words[1:]: b |= fitz.Rect(word[:4])
    pix = page.get_pixmap(matrix=fitz.Matrix(.5,.5), alpha=False)
    thumb = Image.frombytes('RGB', [pix.width,pix.height], pix.samples)
    thumbs.append(thumb)
    pages.append({'page':i+1,'page_size':[page.rect.width,page.rect.height], 'word_margins_pt':[round(b.x0,2),round(b.y0,2),round(page.rect.width-b.x1,2),round(page.rect.height-b.y1,2)]})
w=max(im.width for im in thumbs); h=max(im.height for im in thumbs)
sheet=Image.new('RGB',(4*w,((len(thumbs)+3)//4)*(h+20)),'#888')
draw=ImageDraw.Draw(sheet)
for i,im in enumerate(thumbs):
    x=(i%4)*w; y=(i//4)*(h+20); sheet.paste(im,(x,y));draw.text((x+5,y+h+2),str(i+1),fill='white')
sheet.save(root/'research/ch70-print-successor-contact.png')
print(json.dumps({'sha256':hashlib.sha256((root/'chapters/ch70.html').read_bytes()).hexdigest(),'pages':pages,'solution_mentions':all_text.count('Solution')},indent=2))
