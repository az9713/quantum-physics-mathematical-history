from pathlib import Path
import fitz,hashlib,json
from PIL import Image
b=Path(__file__).resolve().parents[1]
r=b/'research/ch28-pages';r.mkdir(exist_ok=True)
meta={}
for v,first,last,off,front in [(38,411,426,8,[5]),(39,499,518,8,[5,6]),(41,239,267,14,[8]),(44,455,472,16,[13]),(49,619,636,8,[5,6])]:
 p=next((b/'sources/primary').glob(f'*zphys{v}_volume.pdf'));d=fitz.open(p)
 meta[v]=dict(path=str(p.relative_to(b)),sha256=hashlib.sha256(p.read_bytes()).hexdigest(),offset=off,pages=[first,last],pdfcontents=front)
 if v!=38:assert hashlib.sha1(p.read_bytes()).hexdigest()==json.loads((b/f'research/ch28-ia{v}.json').read_text())['file']['sha1']
 out=fitz.open();out.insert_pdf(d,from_page=first+off-1,to_page=last+off-1);out.save(b/f'sources/primary/ch28_paper{v}.pdf')
 for i in front+list(range(first+off,last+1+off)):
  page=d[i-1];k=str(i-off) if i>100 else 'toc'+str(i)
  pix=page.get_pixmap(matrix=fitz.Matrix(900/page.rect.width,900/page.rect.width),colorspace=fitz.csGRAY)
  im=Image.frombytes('L',(pix.width,pix.height),pix.samples)
  im.save(r/f'{v}-{k}.png')
  (r/f'{v}-{k}.txt').write_text(page.get_text(),encoding='utf8')
  if i>100 and (i-off-first)%2==0:sheet=Image.new('L',(1400,1110),255)
  if i>100:
   im.thumbnail((700,1110));sheet.paste(im,(((i-off-first)%2)*700,0))
   if (i-off-first)%2 or i==last+off:sheet.save(r/f's{v}-{i-off-((i-off-first)%2)}.jpg',quality=88)
(b/'research/ch28-sources.json').write_text(json.dumps(meta,indent=2))
