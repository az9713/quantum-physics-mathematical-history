"""Static raw-comparison audit: catches proof text swallowed by HTML tags.
No browser is opened, including for the explicitly preview-blocked C46.
"""
from pathlib import Path
import re,json,hashlib
B=Path(__file__).resolve().parents[1]
rows=[]
for p in sorted((B/'chapters').glob('ch[0-9][0-9]*.html')):
 text=p.read_text(encoding='utf-8');bad=[]
 for m in re.finditer(r'\\\((.*?)\\\)|\\\[(.*?)\\\]',text,re.S):
  content=m.group(1) if m.group(1) is not None else m.group(2)
  for found in re.finditer('<',content):
   pos=m.start()+2+found.start()
   bad.append({'line':text.count('\n',0,pos)+1,'snippet':content[max(0,found.start()-45):found.start()+65],'html_tag_hazard':bool(re.match(r'[A-Za-z!?/]',content[found.start()+1:]))})
 rows.append({'document':p.relative_to(B).as_posix(),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'raw_less_than_in_math':bad})
report={'scope':'Static MathJax-source comparison escaping; no mathematical proof or browser verdict. Authoring files may change after this snapshot. C46 browser restriction is not bypassed.','documents':rows,'raw_comparisons':sum(len(r['raw_less_than_in_math']) for r in rows),'html_tag_hazards':sum(b['html_tag_hazard'] for r in rows for b in r['raw_less_than_in_math'])}
(B/'reviews/root-math-markup-check.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'documents':len(rows),'raw_comparisons':report['raw_comparisons'],'html_tag_hazards':report['html_tag_hazards'],'flagged':[r for r in rows if r['raw_less_than_in_math']]},ensure_ascii=False))
