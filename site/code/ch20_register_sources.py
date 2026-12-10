from pathlib import Path
import json,hashlib
B=Path('book');p=B/'research'/'ch20-ledger.json'; j=json.loads(p.read_text(encoding='utf8'))
for s in j['source_inspection']:
 if s['id']=='S':
  s['file']='sources/primary/ch13_schrodinger1926_iv.pdf'
  s['actually_viewed']='Original printed pages132–134: p133 prior retained image, p132/p134 newly rendered and viewed for C20.'
j['author_checks']={'computation':'code/ch20-results.json; all assertions passed', 'presentation':'research/ch20-validation.json; desktop1440/mobile390,985 MathJax containers,0 errors/failedimages/page overflow/broken links;6 solutions open for print and originalstates restored', 'visual_inspection':'Both final figure PNGs and browser-rendered SVGs inspected; mobile left/right scroll views inspected; print PDF29pages, firstpage and solutionpage26 viewed.', 'review_status':'Author checks only; independent mathematics and history reviews remain required.'}
p.write_text(json.dumps(j,indent=2,ensure_ascii=False),encoding='utf8')
old=json.loads((B/'research'/'ch20-source-masters.json').read_text(encoding='utf8'))
records=[]
for f in sorted((B/'sources'/'primary').glob('ch20_*.pdf')):
 records.append({'file':str(f.relative_to(B)).replace('\\','/'),'bytes':f.stat().st_size,'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'inspection':'See ch20-ledger.json for edition and exact pages actually viewed; acquisition alone is not inspection.'})
(B/'research'/'ch20-source-masters.json').write_text(json.dumps({'files':records,'initial_acquisition_log':old,'additional_acquisition_logs':['ch20-scalar-originals.json','ch20-followup-sources.json'],'note':'Off-by-one leaf map corrected in scalar originals before freeze; metadata leafNum is one-based and PyMuPDF index zero-based. Retypeset and original editions remain separately named.'},indent=2),encoding='utf8')
print('registered',len(records),'unique PDFs')
