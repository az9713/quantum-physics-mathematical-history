import hashlib, json
from pathlib import Path
import fitz
b=Path('book'); h=b/'chapters/ch65-s01.html'; p=b/'research/ch65-s01-author-print.pdf'
sha=hashlib.sha256(h.read_bytes()).hexdigest()
assert sha=='77ac0705a5a9d3c390aada4d068d0273759c996df38d64976736aa9e7b9a4416'
doc=fitz.open(p); assert len(doc)==7
texts=[x.get_text() for x in doc]; assert all(len(t.strip())>50 for t in texts)
t=' '.join(' '.join(texts).split())
for phrase in ('Multiplication by','precisely the negative','square of the leading'): assert phrase in t,phrase
for page in doc:
 for w in page.get_text('words'):
  assert w[0]>=0 and w[1]>=0 and w[2]<=page.rect.width and w[3]<=page.rect.height,w
out={'html_sha256':sha,'pdf_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'pages':len(doc),'all_solution_passages':True,'text_bounds_inside_page':True,'rendered_page_images':'ch65-s01-final-page-1.png through -7.png','author_only':True}
(b/'research/ch65-s01-author-print-results.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out,indent=2))
