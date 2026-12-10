"""Static checks only; no resource is rendered."""
from pathlib import Path
from collections import Counter
import json,re
B=Path(__file__).resolve().parents[1]
paths=[p for p in (B/'chapters').glob('ch*.html') if re.fullmatch(r'ch\d{2}(?:-s\d{2})?\.html',p.name)]+list((B/'bridges').glob('*.html'))
rows=[]
for p in sorted(paths):
 s=re.sub(r'<(?:script|style)\b[^>]*>.*?</(?:script|style)>','',p.read_text(encoding='utf-8'),flags=re.S|re.I)
 bad=[m.group() for m in re.finditer(r'(?<!\\)\\\(.*?(?<!\\)\\\)|(?<!\\)\\\[.*?(?<!\\)\\\]',s,re.S) if re.search(r'<\s*[A-Za-z]',m.group())]
 tags=Counter(re.findall(r'\\tag\*?\{([^}]+)\}',s));dups={k:v for k,v in tags.items() if v>1}
 counts={key:[len(re.findall(r'(?<!\\)'+re.escape(a),s)),len(re.findall(r'(?<!\\)'+re.escape(b),s))] for key,a,b in [('inline',r'\(',r'\)'),('display',r'\[',r'\]')]}
 if bad or dups or any(a!=b for a,b in counts.values()):rows.append({'path':p.relative_to(B).as_posix(),'raw_comparisons':bad,'duplicate_tags':dups,'delimiters':counts})
result={'scope':'Static source flags require human interpretation, not mathematical verdicts','documents':len(paths),'flags':rows}
(B/'reviews/math-markup-static-current.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,ensure_ascii=False,indent=2))
