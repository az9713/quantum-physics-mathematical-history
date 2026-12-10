from pathlib import Path
import hashlib,json,fitz
from PIL import Image

ROOT=Path(__file__).resolve().parents[2]
R=ROOT/'book/research'
CH=ROOT/'book/chapters/ch67-s01.html'
PDF=R/'ch67-s01-print.pdf'
doc=fitz.open(PDF)
pages=[p.get_text() for p in doc]
text=' '.join(' '.join(pages).split())
checks={
 'Problem 1 solution':'the absolute value of the integral on the identity' in text,
 'Problem 2 solution':'Sard’s theorem makes the smooth image measure zero' in text,
 'Problem 3 solution':'Expand through quadratic order' in text and 'covariance restores' in text,
 'Problem 4 solution':'four-gamma trace is' in text and 'Multiplying' in text and 'heat-kernel factor' in text,
}
empty=[i+1 for i,t in enumerate(pages) if len(t.strip())<30]
oob=[]
for i,pg in enumerate(doc,1):
 for w in pg.get_text('words'):
  if w[0]<0 or w[1]<0 or w[2]>pg.rect.width+.5 or w[3]>pg.rect.height+.5:
   oob.append({'page':i,'word':w[4],'bounds':w[:4]})
red=0
for pg in doc:
 pix=pg.get_pixmap(matrix=fitz.Matrix(.8,.8),alpha=False)
 im=Image.frombytes('RGB',[pix.width,pix.height],pix.samples)
 red+=sum(1 for r,g,b in im.getdata() if r>185 and g<95 and b<95)
for n in sorted(set([1,len(doc)//2,len(doc)])):
 doc[n-1].get_pixmap(matrix=fitz.Matrix(1.2,1.2),alpha=False).save(R/f'ch67-s01-print-page-{n:02}.png')
result={
 'chapter_sha256':hashlib.sha256(CH.read_bytes()).hexdigest(),
 'pdf_sha256':hashlib.sha256(PDF.read_bytes()).hexdigest(),
 'pages':len(doc),'page_text_lengths':[len(t.strip()) for t in pages],
 'empty_pages':empty,'solution_checks':checks,'all_solutions_present':all(checks.values()),
 'out_of_bounds_words':oob,'red_error_pixels':red,
 'inspected_page_images':[f'ch67-s01-print-page-{n:02}.png' for n in sorted(set([1,len(doc)//2,len(doc)]))]
}
(R/'ch67-s01-print-results.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,indent=2))

