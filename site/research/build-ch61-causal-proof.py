"""Publish the directly authored proof sources into the existing reader shell."""
from pathlib import Path
import html,hashlib,json,re,markdown
B=Path(__file__).resolve().parents[1]
FILES=[
 'ch61-causal-scaling-root-proof.md','ch61-lorentz-extension-root.md',
 'ch61-linear-insertion-root.md','ch61-ordinary-source-leaf-cancellation-root.md',
 'ch61-graded-ward-legendre-root.md','ch61-proper-insertion-triangular-root.md',
 'ch61-auxiliary-normalizations-root.md','ch61-canonical-transport-root-proof.md',
 'ch61-doublet-root-audit.md','ch61-stability-parameters-root.md',
 'ch61-consistency-restoration-root.md','ch61-prescription-comparison-root.md']
p=B/'bridges/ch61-causal-proof.html'
old=p.read_text(encoding='utf-8')
start=old.index('<section id="proof-1">')
end=old.rindex('</section>')+len('</section>')
parts=[];bindings=[]
for i,name in enumerate(FILES,1):
 source=B/'research'/name;raw=source.read_bytes();s=raw.decode('utf-8')
 title=s.splitlines()[0].lstrip('# ')
 body=markdown.markdown('\n'.join(s.splitlines()[1:]),extensions=['fenced_code','tables'])
 parts.append(f'<section id="proof-{i}"><h2>{i}. {html.escape(title)}</h2>'+body+'</section>')
 bindings.append({'source':name,'sha256':hashlib.sha256(raw).hexdigest()})
prefix=old[:start]
if '/* proof-mobile-wrap */' not in prefix:
 prefix=prefix.replace('</style>','/* proof-mobile-wrap */ main{min-width:0}p,li,td,th{overflow-wrap:anywhere}table{width:100%;table-layout:fixed}</style>',1)
if '/* proof-readable-equations */' not in prefix:
 prefix=prefix.replace('</style>','/* proof-readable-equations */ pre code{font-size:inherit}@media print{pre{font-size:10.5pt;background:transparent;color:#111}}</style>',1)
toc='<ol>'+''.join(f'<li><a href="#proof-{i}">{html.escape((B/"research"/name).read_text(encoding="utf-8").splitlines()[0].lstrip("# "))}</a></li>' for i,name in enumerate(FILES,1))+'</ol>'
prefix=re.sub(r'<ol>.*?</ol>',lambda m:toc,prefix,count=1,flags=re.S)
p.write_text(prefix+''.join(parts)+old[end:],encoding='utf-8')
(B/'research/ch61-causal-proof-bindings.json').write_text(json.dumps({
 'documents':bindings,'reader_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),
 'status':'direct author proof volume; full chapter acceptance remains separate'
},indent=2)+'\n',encoding='utf-8')
print('Published',len(parts),'exactly bound proof sources.')
