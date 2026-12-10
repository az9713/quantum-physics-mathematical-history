"""Preserve original failed audit and bind targeted repairs to current bytes."""
from pathlib import Path
import hashlib,json
B=Path(__file__).resolve().parents[1]
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_text(encoding='utf-8'))
old=read(B/'reviews/root-math-render-audit.json')
new=read(B/'reviews/root-reader-integration-current.json')
target={r['document']:r for r in new['documents']}
def valid(r):
 return bool(r.get('stable_html_during_check',True)) and all(v['documentWidth']<=v['viewport'] and not any(v.get(k,[]) for k in ['mathErrors','redMathNodes','failedImages','pageErrors']) for v in r['viewports'])
rows=[]
for prior in old['documents']:
 name=prior['document']; chosen=target.get(name,prior)
 digest=chosen.get('html_sha256',chosen.get('sha256'))
 rows.append({'document':name,'current_html_sha256':h(B/name),'evidence_html_sha256':digest,'evidence':'root-reader-integration-current.json' if name in target else 'root-math-render-audit.json','render_checks_passed':valid(chosen),'current_hash_matches':digest==h(B/name),'original_finding':not valid(prior)})
for name in ['chapters/ch32.html']:
 if name in target:
  r=target[name];digest=r.get('sha256')
  rows.append({'document':name,'current_html_sha256':h(B/name),'evidence_html_sha256':digest,'evidence':'root-reader-integration-current.json','render_checks_passed':valid(r),'current_hash_matches':digest==h(B/name),'original_finding':False})
out={'scope':'Rendered mathematical notation, width, images and page errors for explicitly listed documents; no scientific-proof, complete-book, or whole-publication-corpus verdict. Original failed report is preserved.','original_report_sha256':h(B/'reviews/root-math-render-audit.json'),'targeted_report_sha256':h(B/'reviews/root-reader-integration-current.json'),'stylesheet_sha256':h(B/'book.css'),'stylesheet_matches_original_audit':old['stylesheet_sha256']==h(B/'book.css'),'documents':rows}
out['passed']=out['stylesheet_matches_original_audit'] and all(r['render_checks_passed'] and r['current_hash_matches'] for r in rows)
(B/'reviews/root-render-resolution.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'documents':len(rows),'passed':out['passed'],'unresolved':[r for r in rows if not r['render_checks_passed'] or not r['current_hash_matches']]}))
