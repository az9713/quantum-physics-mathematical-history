"""Place documentary images inside the existing book, not in a second reader."""
from pathlib import Path
import html,json,re

R=Path(__file__).resolve().parents[1];B=R/'book'
H=html.escape
MARK=r'<!-- (?:historical-images|historical-events|inline-history):start -->.*?<!-- (?:historical-images|historical-events|inline-history):end -->'

def clean(text):
 return re.sub(MARK,'',text,flags=re.S)

def figure(row,prefix='',compact=False):
 creator=re.sub(r'Unknown author\s+Unknown author','Unknown photographer / artist',row['creator'])
 credit=H(creator)+' · <a href="'+H(row['source_page'],quote=True)+'">Archive / source</a> · '
 credit+=('<a href="'+H(row['license_url'],quote=True)+'">'+H(row['license'])+'</a>' if row['license_url'] else H(row['license']))
 if row.get('event_source'):credit+=' · <a href="'+row['event_source']+'">Contemporary event record</a>'
 if row.get('permission_source'):credit+=' · <a href="'+row['permission_source']+'">Reproduction permission</a>'
 return '<!-- inline-history:start --><figure class="historical-illustration'+(' portrait' if compact else '')+'" id="image-'+row['id']+'"><a href="'+prefix+row['file']+'"><img loading="lazy" src="'+prefix+row['file']+'" alt="'+H(row['caption'],quote=True)+'"></a><figcaption>'+H(row['caption'])+'<br><span class="image-credit">'+credit+'</span></figcaption></figure><!-- inline-history:end -->'

def insert(text,block,anchor=None):
 start=0
 if anchor:
  m=re.search(r'<[^>]+\bid=["\']'+re.escape(anchor)+r'["\'][^>]*>',text)
  if not m:raise ValueError('Missing placement anchor: '+anchor)
  start=m.end()
 else:
  m=re.search(r'<h1\b[^>]*>.*?</h1>',text,re.S)
  if not m:raise ValueError('Missing chapter title')
  start=m.end()
 # Place beside an actual prose paragraph, skipping editorial status notes.
 for m in re.finditer(r'<p\b([^>]*)>.*?</p>',text[start:],re.S):
  if not anchor and re.search(r'class=["\'][^"\']*(?:small|source-note)',m.group(1)):continue
  end=start+m.end();return text[:end]+block+text[end:]
 raise ValueError('No paragraph at '+str(anchor))

def build():
 ledger=json.loads((B/'research/historical-image-ledger.json').read_text(encoding='utf-8'))
 images=ledger['images'];rows={x['id']:x for x in images}
 roster=json.loads((B/'research/life-stories.json').read_text(encoding='utf-8'))['people']
 placements=[];modified={}
 def load(rel):
  if rel not in modified:modified[rel]=clean((B/rel).read_text(encoding='utf-8'))
  return modified[rel]
 def place(rel,key,anchor=None,compact=False):
  prefix='../' if '/' in rel else ''
  modified[rel]=insert(load(rel),figure(rows[key],prefix,compact),anchor)
  placements.append({'image':key,'reader':rel,'after_first_paragraph_in':anchor or 'opening','fragment':'image-'+key})
 # Each local portrait/drawing appears in the main chapter or prologue itself.
 primary={'yang':48,'lee':49,'philip_anderson':33,'gell_mann':57}
 for p in roster:
  sid=p['id']
  if sid not in rows:continue
  if p['role']=='classical_prologue_brief':place('prologue.html',sid,sid,True);continue
  chapter=primary.get(sid,int(p['chapter_destinations'][0][1:]))
  rel=f'chapters/ch{chapter:02}.html'
  # Prefer the chapter's own historical discussion where it has one.
  anchor='history' if re.search(r'<h[23]\b[^>]*\bid=["\']history["\']',load(rel)) else None
  place(rel,sid,anchor,True)
  bio='lives/'+sid+'.html'
  if (B/bio).exists():place(bio,sid,None,True)
 family_places={'einstein-elsa':('einstein','separation'),'ehrenfest-music':('einstein','pleasures'),
  'bohr-margrethe':('bohr','margrethe'),'fermi-laura':('fermi','household'),'gross-savani':('gross','people')}
 for key,(sid,anchor) in family_places.items():place('lives/'+sid+'.html',key,anchor)
 events={'bohr-einstein-1930':[('einstein','career'),('bohr','conversation')],
  'copenhagen-1937':[('heisenberg','family'),('bohr','institute')],
  'nambu-nobel-2008':[('nambu','recognition')],'hawaii-1979':[('politzer','caltech')]}
 for key,targets in events.items():
  for sid,anchor in targets:place('lives/'+sid+'.html',key,anchor)
 for key,anchor in [('bohr-einstein-1930','1925'),('copenhagen-1937','war'),
  ('nambu-nobel-2008','manybody'),('hawaii-1979','particles')]:place('historical-narrative.html',key,anchor)
 # Navigation points into the book; the old gallery URL is a compatibility redirect.
 for rel in ('index.html','history.html','historical-narrative.html'):
  load(rel);modified[rel]=re.sub(r'<a\b[^>]*href=["\']illustrated-history\.html["\'][^>]*>.*?</a>','',modified[rel],flags=re.S)
 for rel,text in modified.items():
  css=('../' if '/' in rel else '')+'historical-images.css'
  if '<!-- inline-history:start -->' in text and 'historical-images.css' not in text:
   text=text.replace('</head>','<link rel="stylesheet" href="'+css+'"></head>',1)
  (B/rel).write_text(text,encoding='utf-8',newline='\n')
 css='''.historical-illustration{counter-increment:none;overflow:visible;margin:2rem auto;padding:1rem;border:1px solid #455363;border-radius:8px;max-width:780px;background:#111a24;break-inside:avoid}.historical-illustration>a{display:block}.historical-illustration img{min-width:0;display:block;width:auto;max-width:100%;max-height:560px;margin:auto;object-fit:contain}.historical-illustration.portrait{max-width:340px}.historical-illustration figcaption{font-size:.88rem;line-height:1.6;margin-top:.8rem}.historical-illustration figcaption:before{content:none}.image-credit{font-size:.8rem;color:#b2c1cd;overflow-wrap:anywhere}@media print{.historical-illustration{background:white}.image-credit{color:#333}}'''
 (B/'historical-images.css').write_text(css+'\n',encoding='utf-8',newline='\n')
 (B/'illustrated-history.html').write_text('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="refresh" content="0;url=historical-narrative.html"><title>Continue reading the book</title></head><body><p>The photographs and drawings are embedded in the chapters and life stories. <a href="historical-narrative.html">Continue reading the historical narrative</a>.</p></body></html>',encoding='utf-8',newline='\n')
 (B/'research/historical-image-placements.json').write_text(json.dumps({'scope':'Images embedded beside existing prose, not a separate edition.','placements':placements},indent=2)+'\n',encoding='utf-8',newline='\n')
 print(json.dumps({'inline_placements':len(placements),'main_chapters':len({p['reader'] for p in placements if p['reader'].startswith('chapters/')}),'readers':len(modified)}))

if __name__=='__main__':build()
