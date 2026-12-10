from pathlib import Path
import fitz, json
from PIL import Image

ROOT=Path(__file__).resolve().parents[2]
PDF=ROOT/"book"/"research"/"ch67-print-check.pdf"
OUT=ROOT/"book"/"research"/"ch67-print-check.json"
doc=fitz.open(PDF)
pages=[page.get_text() for page in doc]
alltext=" ".join(" ".join(pages).split())
checks={
 "P1 Pauli trace normalization":"Substitute the trace" in alltext,
 "P2 three-flavor invariant":"Therefore" in alltext and "arg" in alltext,
 "P3 heat-kernel coefficient":"The first surviving term" in alltext and "Grassmann determinants" in alltext,
 "P4 global chiral minimum":"global vacuum minimum" in alltext,
 "P5 susceptibility expansion":"Taylor expansion" in alltext,
 "P6 shape comparison":"equal susceptibility" in alltext,
 "P7 current rotation":"regulated Jacobian" in alltext,
 "closed Problem 2 body":"three mass phases" in alltext and "determinant phase is zero" in alltext,
 "closed Problem 4 body":"Expanding cosines gives" in alltext,
 "closed Problem 6 body":"At" in alltext and "Thus equal susceptibility" in alltext,
}
empty=[i+1 for i,t in enumerate(pages) if len(t.strip())<25]
outbounds=sum(1 for pg in doc for w in pg.get_text("words")
              if w[0]<0 or w[1]<0 or w[2]>pg.rect.width+0.5 or w[3]>pg.rect.height+0.5)
errors=[]
for i,pg in enumerate(doc,1):
 pix=pg.get_pixmap(matrix=fitz.Matrix(1.0,1.0),alpha=False)
 im=Image.frombytes("RGB",[pix.width,pix.height],pix.samples)
 red=sum(1 for r,g,b in im.getdata() if r>150 and g<80 and b<80)
 if red>0: errors.append({"page":i,"red_pixels":red})
result={"pdf":str(PDF),"pages":len(doc),"empty_pages":empty,"solution_checks":checks,
        "out_of_bounds_words":outbounds,"red_error_pixel_pages":errors}
OUT.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
print(json.dumps(result,indent=2))
