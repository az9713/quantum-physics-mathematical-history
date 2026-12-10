from pathlib import Path
import fitz,json
from PIL import Image
ROOT=Path(__file__).resolve().parents[2]; R=ROOT/'book/research'; pdf=R/'ch57-s01-print.pdf'
doc=fitz.open(pdf); pages=[p.get_text() for p in doc]; text=' '.join(' '.join(pages).split())
checks={
 'P1 complete solution':'Four centroids minus rank three leaves exactly one independent relation' in text,
 'P2 complete solution':'form the complete relation space' in text,
 'P3 complete solution':'do not, by themselves, state an empirical mass formula' in text,
 'P4 complete solution':'physical neutral eigenstates still requires the nondegenerate mixing condition' in text,
 'P5 complete solution':'The squared masses are essential' in text,
 'P6 complete solution':'Substitute these equalities into the six-state combination' in text,
 'P7 complete solution':'After a phase redefinition' in text and 'nondegenerate perturbation theory cannot be used' in text,
}
empty=[i+1 for i,t in enumerate(pages) if len(t.strip())<30]
out_of_bounds=sum(1 for pg in doc for w in pg.get_text('words') if w[0]<0 or w[1]<0 or w[2]>pg.rect.width+.5 or w[3]>pg.rect.height+.5)
red=0
for i,pg in enumerate(doc,1):
 pix=pg.get_pixmap(matrix=fitz.Matrix(.8,.8),alpha=False)
 im=Image.frombytes('RGB',[pix.width,pix.height],pix.samples)
 red+=sum(1 for r,g,b in im.getdata() if r>185 and g<95 and b<95)
for n in sorted(set([1,7,13,len(doc)])):
 doc[n-1].get_pixmap(matrix=fitz.Matrix(1.1,1.1),alpha=False).save(R/f'ch57-s01-print-page-{n:02}.png')
result={'chapter_sha256':__import__('hashlib').sha256((ROOT/'book/chapters/ch57-s01.html').read_bytes()).hexdigest(),'pdf_sha256':__import__('hashlib').sha256(pdf.read_bytes()).hexdigest(),'pages':len(doc),'empty_pages':empty,'solution_checks':checks,'all_solutions_present':all(checks.values()),'out_of_bounds_words':out_of_bounds,'red_error_pixels':red}
(R/'ch57-s01-print-results.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,indent=2))
