import json
from pathlib import Path
import fitz

ROOT = Path(r"workspace\book\research")
pdf = ROOT / "life-englert-print-letter.pdf"
doc = fitz.open(pdf)
pages = []
inspect = sorted(set([0, len(doc)//2, len(doc)-1]))
for i, page in enumerate(doc):
    rect = page.rect
    blocks = [b for b in page.get_text("blocks") if len(b) >= 5 and str(b[4]).strip()]
    bounds = [(round(b[0],1),round(b[1],1),round(b[2],1),round(b[3],1)) for b in blocks]
    outside = [box for box in bounds if box[0] < 18 or box[1] < 18 or box[2] > rect.width-18 or box[3] > rect.height-18]
    pages.append({"page":i+1,"width_pt":round(rect.width,1),"height_pt":round(rect.height,1),"text_blocks":len(blocks),"min_x_pt":min((b[0] for b in bounds),default=None),"max_x_pt":max((b[2] for b in bounds),default=None),"min_y_pt":min((b[1] for b in bounds),default=None),"max_y_pt":max((b[3] for b in bounds),default=None),"outside_18pt_safe_area":outside})
    if i in inspect:
        page.get_pixmap(matrix=fitz.Matrix(1.25,1.25),alpha=False).save(ROOT/f"life-englert-print-page-{i+1}.png")
result={"pdf":pdf.name,"page_count":len(doc),"pages":pages,"sample_pages_rendered":[i+1 for i in inspect]}
(ROOT/"life-englert-print-check.json").write_text(json.dumps(result,indent=2),encoding="utf-8")
print(json.dumps(result,indent=2))

