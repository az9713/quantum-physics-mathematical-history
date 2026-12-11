"""Check local source preservation or anonymous live served-byte integrity."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor,as_completed
from urllib.request import Request,urlopen
from urllib.error import HTTPError
from urllib.parse import urljoin
import argparse,json,hashlib,re
R=Path(__file__).resolve().parents[1];S=R/'site'
ap=argparse.ArgumentParser();ap.add_argument('--live');args=ap.parse_args()
(R/'release').mkdir(exist_ok=True)
if not args.live:
 B=R/'book';math_count=0;figure_count=0
 pattern=r'\\\(.+?\\\)|\\\[.+?\\\]'
 for p in sorted((B/'chapters').glob('*.html')):
  if not re.fullmatch(r'ch\d{2}(?:-s\d{2})?\.html',p.name):continue
  a=p.read_text(encoding='utf-8');b=(S/'chapters'/p.name).read_text(encoding='utf-8')
  assert re.findall(pattern,a,re.S)==re.findall(pattern,b,re.S),p.name
  math_count+=1
 for p in (B/'figures').glob('*'):
  if p.suffix not in ('.svg','.png'):continue
  assert p.read_bytes()==(S/'figures'/p.name).read_bytes(),p.name
  figure_count+=1
 report={'result':'PASS','chapter_and_supplement_TeX_unchanged':math_count,
  'scientific_figure_files_byte_identical':figure_count,
  'scope':'Preservation check, not a new scientific proof or reader acceptance.'}
 name='source-preservation.json'
else:
 base=args.live.rstrip('/')+'/'
 manifest=json.loads((S/'publication-manifest.json').read_text(encoding='utf-8'))
 selected=[r for r in manifest['files'] if r['path'].endswith('.html') or r['path'].startswith('sources/images/history/') or r['path'] in (
  'historical-images.css','research/historical-image-ledger.json','research/historical-image-placements.json',
  'book.css','reader.js','plan-reader.js','research/contribution-inventory.js',
  'vendor/mathjax-3.2.2-tex-mml-svg.js','vendor/input/tex/extensions/boldsymbol.js',
  'vendor/MathJax-LICENSE.txt','research/book-incomplete-work.json',
  'research/ch61-direct-ch61-causal-proof.pdf','publication-export.json',
  'figures/ch01-spectrum.png','figures/ch61-scalar-cancellation.png',
  'sources/images/planck-bredig-1933-letter.jpg')]
 def check(row):
  request=Request(urljoin(base,row['path']),headers={'User-Agent':'Textbook-publication-verifier/1.0'})
  with urlopen(request,timeout=60) as r:
   raw=r.read();status=r.status;ctype=r.headers.get('Content-Type','')
  assert status==200 and hashlib.sha256(raw).hexdigest()==row['sha256'],row['path']
  if row['path'].endswith('.html'):assert 'text/html' in ctype,(row['path'],ctype)
  return {'path':row['path'],'status':status,'sha256':row['sha256']}
 results=[]
 with ThreadPoolExecutor(max_workers=6) as pool:
  for f in as_completed([pool.submit(check,r) for r in selected]):results.append(f.result())
 absent=[]
 for path in ('transcript.txt','HANDOFF.md','.codex/config.toml','sources/primary/private-packet.pdf'):
  try:
   with urlopen(Request(urljoin(base,path),headers={'User-Agent':'Textbook-publication-verifier/1.0'}),timeout=30) as r:
    status=r.status
  except HTTPError as e:status=e.code
  assert status==404,(path,status);absent.append({'path':path,'status':status})
 report={'result':'PASS','base':base,'served_byte_matches':len(results),
  'main_chapters_served':sum(bool(re.fullmatch(r'chapters/ch\d{2}\.html',x['path'])) for x in results),
  'supplements_served':sum(bool(re.fullmatch(r'chapters/ch\d{2}-s\d{2}\.html',x['path'])) for x in results),
  'results':sorted(results,key=lambda x:x['path']),'excluded_material_probes':absent,
  'scope':'Anonymous HTTP and byte comparisons; the five refused chapter readers are not rendered.'}
 name='live-publication.json'
(R/'release'/name).write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps({k:v for k,v in report.items() if k not in ('results',)},indent=2))
