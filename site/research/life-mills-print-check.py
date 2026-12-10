import json
from pathlib import Path
import fitz

ROOT=Path(r"workspace")
OUT=ROOT/"book"/"research"
pdf=fitz.open(OUT/"life-mills-print-letter.pdf")
page_records=[]
for i,page in enumerate(pdf):
    words=page.get_text("words")
    rect=page.rect
    if words:
        box=fitz.Rect(min(w[0] for w in words),min(w[1] for w in words),max(w[2] for w in words),max(w[3] for w in words))
        bounds={"left":round(box.x0,1),"top":round(box.y0,1),"right":round(rect.width-box.x1,1),"bottom":round(rect.height-box.y1,1)}
    else: bounds=None
    page_records.append({"page":i+1,"text_chars":len(page.get_text()),"text_bounds_margin_pt":bounds})
    if i in {0,len(pdf)//2,len(pdf)-1}:
        pix=page.get_pixmap(matrix=fitz.Matrix(1.25,1.25),alpha=False)
        pix.save(OUT/f"life-mills-print-page-{i+1}.png")
result={"pages":len(pdf),"page_size_points":[round(pdf[0].rect.width,1),round(pdf[0].rect.height,1)],"pages_with_no_text":[x["page"] for x in page_records if x["text_chars"]==0],"text_bounds":page_records,"rendered_inspection_pages":[1,len(pdf)//2+1,len(pdf)]}
(OUT/"life-mills-print-check.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
print(json.dumps(result,indent=2))
