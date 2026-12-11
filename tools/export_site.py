"""Export the authored reader, keeping research downloads and profiles local.

Run from this workspace. GitHub Actions deploys the committed site/ artifact;
it does not need access to the local, untracked authoring workspace.
"""
from pathlib import Path
from urllib.parse import urlsplit,unquote,quote
import html,json,hashlib,os,re,shutil
from bs4 import BeautifulSoup

ROOT=Path(__file__).resolve().parents[1]
B=ROOT/'book'
OUT=ROOT/'site'
OUT.mkdir(exist_ok=True)
BASE='https://az9713.github.io/quantum-physics-mathematical-history/'
TEXT={'.html','.md','.json','.js','.css','.py','.csv','.yaml','.yml','.txt','.svg'}
SAFE={'.md','.json','.js','.css','.py','.csv','.yaml','.yml','.svg'}
OMIT=re.compile(r'pre-|before-|snapshot|recovery-|\.pre-|freeze|(?:^|[-_])(cookies|storage|session|credentials|secrets|headers)(?:[-_.]|$)',re.I)
selected=set()
for p in B.iterdir():
 if p.is_file() and p.suffix in ('.html','.css','.js','.json','.svg','.csv'):selected.add(p.relative_to(B).as_posix())
for sub in ('chapters','lives','bridges','code','figures','plan','spec','production'):
 for p in (B/sub).glob('*'):
  if not p.is_file() or OMIT.search(p.name):continue
  if sub=='chapters' and not re.fullmatch(r'ch\d{2}(?:-s\d{2})?\.html',p.name):continue
  if p.suffix in SAFE or (sub in ('chapters','lives','bridges') and p.suffix=='.html') or (sub=='figures' and p.suffix=='.png'):
   if p.name in ('author-brief.md','ROOT-CONTINUATION-HANDOFF.md','LATEST.md','CURRENT.md','restart-checkpoint.json','parallel-queue.json','continuous-work-queue.json'):continue
   selected.add(p.relative_to(B).as_posix())
for sub in ('research','reviews'):
 for p in (B/sub).glob('*'):
  if p.is_file() and p.suffix in SAFE and not OMIT.search(p.name):
   selected.add(p.relative_to(B).as_posix())
for p in (B/'vendor').rglob('*'):
 if p.is_file():selected.add(p.relative_to(B).as_posix())
for sub in ('history-ch44-luna-sources','history-ch46-luna-sources'):
 for p in (B/'research'/sub).glob('*.md'):selected.add(p.relative_to(B).as_posix())

# Image reproduction decisions come from item-specific existing ledgers.
media_rights={}
def image_records(node):
 if isinstance(node,dict):
  rights='; '.join(str(v) for k,v in node.items() if re.search(r'rights|reuse|license',k,re.I) and isinstance(v,str))
  if re.search(r'public\s*domain|CC0|CC BY|CC-BY|NoCopyright|PD-ineligible|No restrictions|AIP attribution permission',rights,re.I):
   for key in ('file','local_path','path','image_file'):
    v=node.get(key)
    if isinstance(v,str):
     v=v.replace('\\','/')
     if v.startswith('book/'):v=v[5:]
     if Path(v).suffix.lower() in ('.png','.jpg','.jpeg','.webp') and (B/v).is_file():
      selected.add(v);media_rights[v]=node
  for v in node.values():
   if isinstance(v,(dict,list)):image_records(v)
 elif isinstance(node,list):
  for v in node:image_records(v)
for p in [B/'research/document-images.json',B/'research/historical-image-ledger.json',*(B/'research').glob('life-*-image-ledger.json')]:
 try:image_records(json.loads(p.read_text(encoding='utf-8')))
 except (ValueError,UnicodeError):pass
# Authored printable proof volume, not downloaded publication PDFs.
for rel in ('research/ch61-direct-ch61-causal-proof.pdf',):
 if (B/rel).is_file():selected.add(rel)
invalid_json={}
for rel in list(selected):
 if rel.endswith('.json'):
  try:json.loads((B/rel).read_text(encoding='utf-8-sig'))
  except (ValueError,UnicodeError):
   invalid_json[rel]={'target':rel,'reason':'Local incomplete or invalid JSON artifact; not a public data record'}
   selected.remove(rel)

# Close safe author-data references; never recurse into downloaded originals,
# browser profiles, snapshots or unlisted archival images.
def target(rel,ref):
 u=urlsplit(ref.replace('\\','/'))
 if u.scheme or u.netloc or not u.path:return None
 p=(B/rel).parent/unquote(u.path)
 try:return p.resolve().relative_to(B.resolve()).as_posix()
 except ValueError:return None
def html_refs(text):
 d=BeautifulSoup(text,'html.parser')
 return [(e,a,e[a]) for e in d.find_all(True) for a in ('href','src','poster') if e.has_attr(a)]
changed=True
while changed:
 changed=False
 for rel in list(selected):
  if not rel.endswith('.html'):continue
  text=(B/rel).read_text(encoding='utf-8')
  for _,_,ref in html_refs(text):
   t=target(rel,ref)
   if t and t not in selected and t not in invalid_json and (B/t).is_file() and Path(t).suffix in SAFE and not OMIT.search(t) and not any(x in Path(t).parts for x in ('sources','vendor','__pycache__')):
    selected.add(t);changed=True

def sanitize(text,rel):
 if rel.startswith('vendor/'):return text,0
 count=0
 # Both literal and JSON-escaped Windows paths. Do not scrub historical people
 # merely because their surname happens to be Simon.
 root=str(ROOT)
 for value in (ROOT.as_uri(),root.replace('\\','\\\\'),root,root.replace('\\','/')):
  n=text.count(value);text=text.replace(value,'workspace');count+=n
 text,n=re.subn(r'(?:\\\\\?\\)?[A-Za-z]:[\\/]+Users[\\/]+[^\\/\s"<>:\x60]+','[local-home]',text,flags=re.I);count+=n
 text,n=re.subn(r'file:/{2,3}','[local-file]/',text,flags=re.I);count+=n
 text,n=re.subn(r'https?://(?:localhost|127\.0\.0\.1)(?::\d+)?','[local-preview]',text,flags=re.I);count+=n
 text,n=re.subn(r'(?<![\w.+-])[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}(?![\w.-])','[email omitted]',text)
 count+=n
 return text,count

excluded=dict(invalid_json)
records=[]
for rel in sorted(selected):
 p=B/rel;dest=OUT/rel;dest.parent.mkdir(parents=True,exist_ok=True)
 raw=p.read_bytes();rewrites=0;redactions=0
 if p.suffix in TEXT:
  text=raw.decode('utf-8-sig')
  if p.suffix=='.html':
   # Attribute-only replacement preserves the authored scientific body,
   # including MathJax TeX and its exact backslash conventions.
   def replacement(m):
    attr,q,ref=m.group(1),m.group(2),html.unescape(m.group(3))
    t=target(rel,ref)
    local_endpoint=bool(re.match(r'https?://(?:localhost|127\.0\.0\.1)',ref,re.I))
    if not local_endpoint and (t is None or t in selected or t in {'contents.html','publication-notes.html','attributions.html'}):return m.group(0)
    why='Local research download or internal artifact; not part of the public reader'
    if t and not (B/t).exists():why='Referenced local artifact was absent at export'
    key=t or ref;excluded[key]={'target':key,'reason':why}
    notice=os.path.relpath(OUT/'publication-notes.html',dest.parent).replace('\\','/')+'?artifact='+quote(key,safe='')
    if attr.lower() in ('src','poster'):
     # A source image with no item-specific reuse decision is linked, not
     # silently redistributed or replaced by an invented facsimile.
     return attr+'='+q+'data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 width=%22640%22 height=%2290%22%3E%3Crect width=%22640%22 height=%2290%22 fill=%22%23192330%22/%3E%3Ctext x=%2220%22 y=%2250%22 fill=%22%23e8edf4%22 font-size=%2218%22%3ESource image: consult the linked archive / publication%3C/text%3E%3C/svg%3E'+q
    return attr+'='+q+html.escape(notice,quote=True)+q
   before=text
   text=re.sub(r'\b(href|src|poster)\s*=\s*(["\'])(.*?)\2',replacement,text,flags=re.I|re.S)
   rewrites=int(text!=before)
   if rel=='index.html':
    nav='<nav class="public-explore" aria-label="Explore the published book"><a href="contents.html">All chapters &amp; supplements</a><a href="chapters/ch01.html">Start reading</a><a href="history.html">History &amp; lives</a><a href="illustrated-history.html">Photographs &amp; families</a><a href="scientist-relationships.html">Scientist relationships</a><a href="archive-gallery.html">Archive gallery</a><a href="incomplete-work.html">Unfinished work</a><a href="publication-notes.html">Edition notes</a></nav>'
    text=text.replace('<div class="kicker">',nav+'<div class="kicker">',1)
    text=text.replace('Further proofs and portraits are being written.','Further proof, source and integration work remains documented in the unfinished-work report.')
  if p.suffix=='.json':
   def clean_json(node):
    if isinstance(node,str):
     cleaned,n=sanitize(node,rel);return cleaned,n
    if isinstance(node,list):
     total=0;out=[]
     for v in node:
      v,n=clean_json(v);out.append(v);total+=n
     return out,total
    if isinstance(node,dict):
     total=0;out={}
     for k,v in node.items():
      key,n=sanitize(k,rel);total+=n
      value,n=clean_json(v);total+=n
      if key in out:raise ValueError('Redaction collided with a public JSON key in '+rel)
      out[key]=value
     return out,total
    return node,0
   cleaned,redactions=clean_json(json.loads(text))
   text=json.dumps(cleaned,ensure_ascii=False,indent=2)+'\n'
  else:text,redactions=sanitize(text,rel)
  dest.write_text(text,encoding='utf-8',newline='\n')
 else:shutil.copyfile(p,dest)
 records.append({'path':rel,'original_sha256':hashlib.sha256(raw).hexdigest(),
  'public_sha256':hashlib.sha256(dest.read_bytes()).hexdigest(),
  'metadata_redactions':redactions,'link_adjustments':bool(rewrites)})

def esc(s):return html.escape(str(s),quote=True)
def shell(title,body):
 return '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>'+esc(title)+'</title><link rel="stylesheet" href="book.css"><style>.entry{border:1px solid var(--rule);padding:18px;margin:14px 0}.entry h3{margin-top:0}.quick{display:flex;flex-wrap:wrap;gap:12px 22px}input{width:100%}[hidden]{display:none!important}</style></head><body><main><nav><a href="index.html">Book home</a><a href="contents.html">All contents</a><a href="history.html">History</a><a href="incomplete-work.html">Unfinished work</a></nav><h1>'+esc(title)+'</h1>'+body+'</main></body></html>'
plan=json.loads((B/'plan/chapters.json').read_text(encoding='utf-8'))
entries=[]
for c in plan['chapters']:
 n=c['number'];path=f'chapters/ch{n:02}.html'
 supplements=sorted(x for x in selected if re.fullmatch(f'chapters/ch{n:02}-s\\d{{2}}\\.html',x))
 extra='<ul>'+''.join('<li><a href="'+s+'">'+esc(BeautifulSoup((B/s).read_text(encoding='utf-8'),'html.parser').find('h1').get_text(' ',strip=True))+'</a></li>' for s in supplements)+'</ul>' if supplements else ''
 entries.append('<article class="entry"><h3><a href="'+path+'">'+esc(c['id']+' · '+c['title'])+'</a></h3><p class="small">'+esc(str(c.get('era','')))+' · '+esc(', '.join(c.get('scientists',[])).replace('_',' '))+'</p>'+extra+'</article>')
body='<p class="lead">72 main chapters, 23 supplementary manuscripts and the mathematical proof companions. This is an advanced work in progress; bounded review status and missing work are documented separately.</p><div class="quick"><a href="chapters/ch01.html">Begin with Planck</a><a href="prologue.html">Classical prologue</a><a href="plan.html">Mathematical dependency map</a><a href="history.html#portraits">34 life portraits</a><a href="bibliography.html">Original-publication references</a></div><label for="find">Find a chapter, scientist or topic</label><input id="find" type="search" placeholder="Planck, spin, relativity, fields…"><p id="matches" role="status">72 chapters</p><div id="entries">'+''.join(entries)+'</div><h2>Mathematical bridges</h2><ul>'+''.join('<li><a href="'+x+'">'+esc(BeautifulSoup((B/x).read_text(encoding='utf-8'),'html.parser').find('title').get_text())+'</a></li>' for x in sorted(selected) if x.startswith('bridges/') and x.endswith('.html'))+'</ul><script>document.getElementById("find").addEventListener("input",function(){const q=this.value.toLowerCase();let n=0;document.querySelectorAll("#entries .entry").forEach(function(e){e.hidden=!e.textContent.toLowerCase().includes(q);if(!e.hidden)n++;});document.getElementById("matches").textContent=n+" of 72 chapters";});</script>'
(OUT/'contents.html').write_text(shell('Explore the book',body),encoding='utf-8')
body='<p class="lead">Quantum Physics: A Mathematical History — public reader edition.</p><h2>Scientific status</h2><p>All 72 main drafts exist. The saved bounded main-review checkpoint is 66 of 72; Chapters 43, 44, 46, 55, 60 and 61 remain pending. A chapter review is not exhaustive original-publication coverage, human peer review, formal proof verification or final book acceptance. Consult <a href="incomplete-work.html">the complete unfinished-work report</a>.</p><h2>What is published</h2><p>The authored HTML readers, scientific figures, numerical code/data, documentary images with recorded item-specific reuse evidence, and supporting author/review records are included. Bulk downloaded original papers, full source scans, OCR packets, browser profiles, private session data and local handoffs are not redistributed.</p><p>Original publications remain cited through publisher, institutional and archival links in the text. An internal research-packet link may lead here when its source file is not part of the public edition. This does not claim that the original publication itself is unavailable.</p><p id="artifact-note"></p><h2>Documentary images and attribution</h2><p>Item-specific source, credit and reuse qualifications remain in the relevant captions and image ledgers. U.S.-only public-domain statements are not presented as worldwide licenses. Third-party material retains its own rights; no blanket open license is asserted for it.</p><h2>Review and export provenance</h2><p>Public copies remove local machine paths and personal email addresses and adjust links to excluded research packets. Original scientific review hashes refer to their preserved authoring versions; the public edition has a separate <a href="publication-manifest.json">file manifest</a>. Metadata sanitization and navigation do not extend the scope of any mathematical or historical review.</p><p>Five chapter-specific reader checks remain recorded as refused/unverified; publication is not a new reader or mathematical acceptance. The public site verification covers representative permitted pages and static checks.</p><p><a href="https://github.com/az9713/quantum-physics-mathematical-history">Repository and publication workflow</a> · <a href="vendor/README.md">Bundled MathJax provenance</a></p><script>const p=new URLSearchParams(location.search).get("artifact");if(p)document.getElementById("artifact-note").textContent="Referenced local research artifact: "+p+". Use the cited original-publication or archive links in the relevant chapter.";</script>'
(OUT/'publication-notes.html').write_text(shell('About this public edition',body),encoding='utf-8')
(OUT/'404.html').write_text(shell('Find your place in the book','<p>This address is not part of the current public edition.</p><p><a href="'+BASE+'contents.html">Browse all chapters</a> · <a href="'+BASE+'index.html">Book home</a></p>'),encoding='utf-8')
(OUT/'.nojekyll').write_text('',encoding='utf-8')
license_path=ROOT/'tools/third-party/MathJax-LICENSE.txt'
if not license_path.is_file():raise RuntimeError('The pinned MathJax license must be included.')
shutil.copyfile(license_path,OUT/'vendor/MathJax-LICENSE.txt')
credits=['# Asset attribution and rights notes','',
 'MathJax 3.2.2 is bundled without changes under its Apache 2.0 license. The original notices remain in the JavaScript components. [Full license](site/vendor/MathJax-LICENSE.txt).','',
 'Documentary images retain the item-specific qualifications below. Public viewability is not a general reproduction license. U.S.-only public-domain statements are not worldwide expiry claims. Source captions and ledgers carry additional provenance and limits.','']
credit_html=[]
for path,r in sorted(media_rights.items()):
 title=r.get('document',r.get('work',r.get('publication',r.get('catalogue_title',path))))
 rights='; '.join(str(v) for k,v in r.items() if re.search(r'rights|reuse|license',k,re.I) and isinstance(v,str))
 creator='; '.join(dict.fromkeys(str(v) for v in (r.get('creator'),r.get('credit'),r.get('author')) if v)) or 'See source ledger'
 source_url=r.get('source_page',r.get('source_url',r.get('license_url','')))
 credits.extend(['## '+str(title),'','- File: '+path,'- Credit: '+str(creator),'- Rights: '+rights]+(['- Source: '+source_url] if source_url else [])+[''])
 credit_html.append('<article class="entry"><h2>'+esc(title)+'</h2><p>'+esc(creator)+'</p><p>'+esc(rights)+'</p><p>'+('<a href="'+esc(source_url)+'">Source / rights record</a>' if source_url else 'See the item-specific image ledger and reader caption.')+'</p></article>')
(ROOT/'ATTRIBUTIONS.md').write_text('\n'.join(credits),encoding='utf-8')
(OUT/'attributions.html').write_text(shell('Image and software attribution','<p>MathJax 3.2.2: <a href="vendor/MathJax-LICENSE.txt">Apache 2.0 license</a>. Original component notices are preserved.</p>'+''.join(credit_html)),encoding='utf-8')
(OUT/'publication-export.json').write_text(json.dumps({'edition':'public work-in-progress reader','files':records,
 'excluded_local_references':list(excluded.values()),'documentary_media_reuse_records':media_rights},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
# Hash the public artifact, excluding the self-referential manifest itself.
pub=[{'path':p.relative_to(OUT).as_posix(),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in sorted(OUT.rglob('*')) if p.is_file() and p.name!='publication-manifest.json']
(OUT/'publication-manifest.json').write_text(json.dumps({'edition':'public work-in-progress reader','files':pub},indent=2)+'\n',encoding='utf-8')
(ROOT/'PUBLICATION.md').write_text('# Public reader edition\n\nThe Git repository contains the clean site/ export; the local book/ research workspace stays untracked. GitHub Pages deploys site/ through the checked-in workflow. Rebuild from the authoring workspace with python tools/export_site.py, then run python tools/check_site.py before committing explicit public paths.\n\nThe public edition preserves the work-in-progress status. It excludes downloaded original-paper packets, browser profiles, local handoffs and private session data. Source citations and item-specific documentary-image credits remain in the readers. Public copies redact private machine paths and personal emails; internal source-packet links are redirected to the public edition notes. The public file manifest is distinct from original scientific review hashes.\n\nNo blanket license is granted by publication. Third-party assets retain their own license or rights statements, including MathJax and individually credited archival images.\n',encoding='utf-8')
print(json.dumps({'public_files':len(pub)+1,'public_MB':round(sum(x['bytes'] for x in pub)/1024**2,2),
 'documentary_images_with_rights_records':len(media_rights),'excluded_local_references':len(excluded),
 'metadata_redactions':sum(x['metadata_redactions'] for x in records)},indent=2))
