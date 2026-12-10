import json,fitz
from pathlib import Path
ROOT=Path(r"workspace"); OUT=ROOT/"book"/"research"; pdf=OUT/"life-goldstone-print-letter.pdf"; d=fitz.open(pdf)
pages=len(d); targets=sorted(set([0,pages//2,pages-1])); rendered=[]
for i in targets:
 pix=d[i].get_pixmap(matrix=fitz.Matrix(1.4,1.4),alpha=False); name=f"life-goldstone-print-page-{i+1}.png"; pix.save(OUT/name); rendered.append(name)
blanks=[]
for i,p in enumerate(d):
 t=p.get_text().strip();
 if not t: blanks.append(i+1)
res={"pdf":"life-goldstone-print-letter.pdf","page_count":pages,"page_size_points":[round(d[0].rect.width,1),round(d[0].rect.height,1)],"blank_pages":blanks,"rendered_pages":rendered,"notes":"Text extraction used to flag blank pages; rendered pages inspected separately."}
(OUT/"life-goldstone-print-check.json").write_text(json.dumps(res,indent=2)+"\n",encoding="utf-8"); print(json.dumps(res,indent=2))
