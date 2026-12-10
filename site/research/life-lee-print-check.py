import json
from pathlib import Path
import fitz
from PIL import Image

root=Path(r"workspace\book\research")
pdf=root/"life-lee-print-letter.pdf"
doc=fitz.open(pdf)
count=len(doc)
indices=sorted(set([0,count//2,count-1]))
records=[]
for i in indices:
    page=doc[i]
    output=root/f"life-lee-print-page-{i+1}.png"
    page.get_pixmap(matrix=fitz.Matrix(1.35,1.35),alpha=False).save(output)
    img=Image.open(output).convert("RGB")
    corners=[img.getpixel((0,0)),img.getpixel((img.width-1,0)),img.getpixel((0,img.height-1)),img.getpixel((img.width-1,img.height-1))]
    blocks=[b[:4] for b in page.get_text("blocks") if len(b)>=5 and str(b[4]).strip()]
    rect=page.rect
    outside=[b for b in blocks if b[0]<0 or b[1]<0 or b[2]>rect.width or b[3]>rect.height]
    records.append({"page":i+1,"size_pt":[rect.width,rect.height],"text_blocks":len(blocks),"text_outside_page":len(outside),"corner_rgb":corners,"render":output.name,"text_excerpt":page.get_text()[:220]})
result={"pdf_pages":count,"pdf_bytes":pdf.stat().st_size,"inspected_pages":records}
(root/"life-lee-print-check.json").write_text(json.dumps(result,indent=2),encoding="utf-8")
print(json.dumps(result,indent=2))
