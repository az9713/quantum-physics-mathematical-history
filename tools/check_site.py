"""Dependency-free static publication checks, also run by GitHub Actions."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import re,json,hashlib,sys
R=Path(__file__).resolve().parents[1];S=R/'site'
class Reader(HTMLParser):
 def __init__(self):super().__init__(convert_charrefs=True);self.ids=[];self.refs=[];self.links=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'id' in a:self.ids.append(a['id'])
  for k in ('href','src','poster'):
   if k in a:self.refs.append((tag,k,a[k]))
  if tag=='a':self.links.append(a)
cache={}
def parse(p):
 if p not in cache:
  d=Reader();d.feed(p.read_text(encoding='utf-8-sig'));cache[p]=d
 return cache[p]
errors=[];links=0
htmls=sorted(S.rglob('*.html'))
for p in htmls:
 d=parse(p)
 if len(d.ids)!=len(set(d.ids)):errors.append({'file':p.relative_to(S).as_posix(),'issue':'duplicate IDs'})
 for tag,attr,ref in d.refs:
  u=urlsplit(ref)
  if u.scheme or u.netloc:continue
  target=(p.parent/unquote(u.path)).resolve() if u.path else p.resolve()
  if not target.is_relative_to(S.resolve()):errors.append({'file':p.relative_to(S).as_posix(),'issue':'link escapes public site'});continue
  if not target.is_file():
   errors.append({'file':p.relative_to(S).as_posix(),'issue':'missing local target','target':ref});continue
  if u.fragment and target.suffix=='.html' and unquote(u.fragment) not in parse(target).ids:
   errors.append({'file':p.relative_to(S).as_posix(),'issue':'missing fragment','target':ref})
  links+=1
main=sorted(p for p in (S/'chapters').glob('*.html') if re.fullmatch(r'ch\d{2}\.html',p.name))
supp=sorted(p for p in (S/'chapters').glob('*.html') if re.fullmatch(r'ch\d{2}-s\d{2}\.html',p.name))
assert len(main)==72 and len(supp)==23,(len(main),len(supp))
for n,p in enumerate(main,1):
 d=parse(p)
 for rel,expected in [('prev','../index.html' if n==1 else f'ch{n-1:02}.html'),('next','../index.html' if n==72 else f'ch{n+1:02}.html')]:
  if not any(a.get('href')==expected and rel in a.get('rel','').split() for a in d.links):
   errors.append({'file':p.relative_to(S).as_posix(),'issue':'missing immediate '+rel+' navigation'})
contents=parse(S/'contents.html')
for p in main+supp:
 if not any(a.get('href')==p.relative_to(S).as_posix() for a in contents.links):
  errors.append({'file':'contents.html','issue':'missing chapter/supplement link','target':p.name})
privacy=[]
secret_patterns=[r'gh[pousr]_[A-Za-z0-9]{30,}',r'github_pat_[A-Za-z0-9_]{40,}',r'AKIA[0-9A-Z]{16}',r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----',r'sk-(?:proj-)?[A-Za-z0-9_-]{35,}']
private_path=re.compile(r'[A-Za-z]:[\\/]+Users[\\/]+[A-Za-z0-9_.-]+',re.I)
for p in S.rglob('*'):
 if not p.is_file():continue
 rel=p.relative_to(S).as_posix()
 if any(k in p.parts for k in ('__pycache__','Default','Sessions','Local Storage','.codex')):
  privacy.append({'file':rel,'issue':'private/profile directory'})
 if p.stat().st_size>=95*1024*1024:privacy.append({'file':rel,'issue':'oversized public file'})
 if p.suffix.lower() in ('.html','.md','.json','.js','.css','.py','.svg','.yaml','.yml','.csv','.txt'):
  text=p.read_text(encoding='utf-8-sig')
  if private_path.search(text):privacy.append({'file':rel,'issue':'private home path'})
  for i,pattern in enumerate(secret_patterns):
   if re.search(pattern,text):privacy.append({'file':rel,'issue':'credential-shaped value','rule':i})
 if p.suffix=='.json':
  try:json.loads(p.read_text(encoding='utf-8-sig'))
  except ValueError:errors.append({'file':rel,'issue':'invalid JSON'})
pdfs=[p.relative_to(S).as_posix() for p in S.rglob('*.pdf')]
assert pdfs==['research/ch61-direct-ch61-causal-proof.pdf'],pdfs
assert (S/'vendor/MathJax-LICENSE.txt').exists()
manifest=json.loads((S/'publication-manifest.json').read_text(encoding='utf-8'))
for row in manifest['files']:
 p=S/row['path']
 if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest()!=row['sha256']:
  errors.append({'file':row['path'],'issue':'public manifest mismatch'})
result={'result':'PASS' if not errors and not privacy else 'FAIL','main_chapters':len(main),
 'supplements':len(supp),'html_readers':len(htmls),'checked_local_references':links,
 'public_manifest_files':len(manifest['files']),'errors':errors,'privacy_findings':privacy,
 'reader_scope':'Static checks only; no chapter is rendered or scientifically accepted by this check.'}
print(json.dumps(result,indent=2))
if errors or privacy:sys.exit(1)
