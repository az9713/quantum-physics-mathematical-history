"""Freeze C21-owned artifacts and inspect print bounds without touching shared files."""
from pathlib import Path
import json,hashlib,re
import fitz
ROOT=Path(__file__).resolve().parents[1]
paths=[ROOT/'chapters/ch21.html']
for folder in ['code','figures','research']:
 paths.extend(sorted((ROOT/folder).glob('ch21*')))
report={'author_only':True,'chapter_sha256':hashlib.sha256(paths[0].read_bytes()).hexdigest(),'files':[]}
for p in paths:
 if p.is_file() and p.name!='ch21-manifest.json':
  report['files'].append({'path':str(p.relative_to(ROOT)),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
d=fitz.open(ROOT/'research/ch21-print-check.pdf')
bounds=[]; problems=[]
for i,page in enumerate(d):
 for b in page.get_text('dict')['blocks']:
  for line in b.get('lines',[]):
   for span in line['spans']:
    x0,y0,x1,y1=span['bbox']
    if x0<-.5 or y0<-.5 or x1>page.rect.width+.5 or y1>page.rect.height+.5:
     bounds.append({'page':i+1,'text':span['text'],'bbox':span['bbox']})
 if re.search(r'Problem 21\.[1-8] —',page.get_text()):problems.append(i+1)
text='\n'.join(p.get_text() for p in d)
report['print']={'pages':len(d),'solution_headings':text.count('Complete solution'),'text_spans_outside_page':bounds,'problem_pages':problems}
assert not bounds
assert report['print']['solution_headings']==8
if problems:
 d[problems[0]-1].get_pixmap(matrix=fitz.Matrix(1.2,1.2)).save(ROOT/'research/ch21-print-solutions.png')
(ROOT/'research/ch21-manifest.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print(json.dumps({'chapter_sha256':report['chapter_sha256'],'files':len(report['files']),'print':report['print']},indent=2))
