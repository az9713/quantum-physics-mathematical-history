"""Curate catalogue-identified historical images; never infer sitters from faces.

Research metadata is a local cache. The public ledger records each selected
object, its reproduction terms, date uncertainty and downloaded-byte digest.
Run with --download to acquire the explicitly selected objects, then run
without arguments to regenerate the gallery and insert additive reader blocks.
"""
from pathlib import Path
from urllib.request import Request,urlopen
from concurrent.futures import ThreadPoolExecutor
import hashlib,html,json,re,sys,time
from PIL import Image,ImageOps,ImageDraw

R=Path(__file__).resolve().parents[1]; B=R/'book'
C=R/'publication-local/historical-image-research'
UA='QuantumHistoryBook/1.0 (https://github.com/az9713/quantum-physics-mathematical-history)'
H=html.escape
roster=json.loads((B/'research/life-stories.json').read_text(encoding='utf-8'))['people']
names={p['id']:p['name'] for p in roster}

# Dates are photographic/artwork dates, not repository upload timestamps.
dates={'planck':'c. 1930','einstein':'1947; repository-cleaned reproduction',
'rutherford':'Undated; restored repository reproduction','bohr':'c. 1922',
'bose':'1925, London','de_broglie':'1929','born':'Undated','jordan':'1920s',
'heisenberg':'1933','schrodinger':'1933','pauli':'1945','dirac':'1933',
'fermi':'1943–1949','carl_anderson':'Undated; catalogue digitization date is not the photographic date',
'wu':'Undated; catalogue digitization date is not the photographic date',
'yang':'Undated; crop from a group photograph','mills':'Undated; 2020 is the upload date',
'lee':'1957','nambu':'20 May 2005, Franklin Institute medal ceremony',
'philip_anderson':'17 June 2003, Yale','brout':'Undated; 2008 is the original upload date',
'englert':'7 December 2013, Nobel press conference','higgs':'7 December 2013, Nobel press conference',
'gell_mann':'28 January 2012, Davos','zweig':'12 November 2015, Nanyang Technological University',
'weinberg':'16 October 2010, Texas Book Festival','salam':'30 May 1987, Amsterdam',
'gross':'9 December 2017, Nobel Week Dialogue','wilczek':'December 2004, Stockholm press conference',
'politzer':'August 1979, Hawaii conference; crop from a group photograph',
'minkowski':'1909 publication','grossmann':'1909','schwarzschild':'Undated',
'galileo':'c. 1640, painted portrait','kepler':'Early seventeenth-century engraving; exact date uncertain',
'huygens':'1671, painted portrait','wren':'1711, painted portrait','halley':'c. 1690, painted portrait',
'newton':'1689 portrait; brightened repository reproduction','hooke':'1665, Micrographia instrument drawing'}
override={'philip_anderson':'File:Philip Warren Anderson.jpg','gross':'File:David Gross 05.jpg',
'kepler':'File:Johannes Kepler, van der Heyden.jpg','hooke':'File:Hooke-microscope.png'}
events=[
('einstein-elsa','File:Albert u Elsa Einstein 1921 NY 31011.jpg',['einstein'],'Families','June 1921, Washington, D.C.',
'Albert and Elsa Einstein outside the War and Navy Building. The archival description identifies Washington; the repository filename contains “NY” and should not be used as the location evidence.'),
('bohr-margrethe','File:Niels Bohr and Margrethe engaged 1910.jpg',['bohr'],'Families','1910',
'Niels Bohr and Margrethe Nørlund at the time of their engagement. The image puts their shared life alongside the later institutional history; it does not establish who performed particular scientific tasks.'),
('fermi-laura','File:Laura and Enrico Fermi 1954.jpg',['fermi'],'Families','1954',
'Laura and Enrico Fermi. This household portrait belongs beside the account of migration, family life and Enrico’s final year; the photograph alone does not document those events.'),
('gross-savani','File:David Gross and Jacquelyn Savani in Santa Barbara.jpg',['gross'],'Families','Undated; uploaded in 2004',
'David Gross and his wife Jacquelyn Savani in Santa Barbara, as identified by the photographer. The upload date is not a verified photographic date.'),
('ehrenfest-music','File:Paul Ehrenfest on the Hupfeld grand piano with Paul junior and Albert Einstein, Leiden, 1920.jpg',['einstein'],'Families','1920, Leiden',
'Paul Ehrenfest at the piano with his son Paul and Albert Einstein. Paul junior is Ehrenfest’s son. This domestic scene is evidence of company and music, not a staged reconstruction of a scientific discussion.'),
('bohr-einstein-1930','File:Niels Bohr Albert Einstein2 by Ehrenfest.jpg',['bohr','einstein'],'Meetings','1930, Solvay conference',
'Niels Bohr and Albert Einstein, photographed by Paul Ehrenfest at the 1930 Solvay conference. This is a different event from the frequently reproduced 1927 group photograph.'),
('copenhagen-1937','File:Group conversion at Copenhagen Conference in 1937.jpg',['bohr','heisenberg'],'Meetings','1937, Copenhagen conference',
'From left: an unidentified participant, Victor Weisskopf in the background, Elisabeth Heisenberg, Niels Bohr and Werner Heisenberg. Emilio Segrè’s photograph records spouses and colleagues within the conference’s social world.'),
('nambu-nobel-2008','File:Nobel Prize award ceremony for Yoichiro Nambu.jpg',['nambu'],'Prizes','10 December 2008, Chicago',
'A scene at the Chicago presentation of Yoichiro Nambu’s Nobel Prize. The University of Chicago announced a separate presentation by the Swedish ambassador at International House that day. This photograph is not a portrait of the Stockholm laureates.'),
('hawaii-1979','File:J.J. Sakurai, H.D. Politzer, V. Peterson, G. Flugge, and J. Steinberger.jpg',['politzer'],'Meetings','August 1979, Hawaii conference',
'J. J. Sakurai, H. D. Politzer, V. Peterson, G. Flügge and J. Steinberger, identified by the archive. The companion Politzer portrait is a crop of this conference photograph.'),
]

def acquire():
 candidates=json.loads((C/'candidates.json').read_text(encoding='utf-8'))
 bytitle={x['title']:x for x in candidates}; rows=[]
 for p in roster:
  sid=p['id']
  if sid=='goldstone':continue
  x=bytitle[override[sid]] if sid in override else next(x for x in candidates if sid in x['people'])
  caption=f"{names[sid]}. {dates[sid]}."
  if sid=='hooke':caption='Robert Hooke’s microscope, Scheme I of Micrographia (1665). This is an instrument drawing, not an authenticated portrait of Hooke.'
  if sid=='nambu':caption+=' The occasion is the Franklin Institute medal ceremony, not the 2008 Nobel presentation.'
  if sid in ('higgs','englert','wilczek'):caption+=' This is a press appearance, not the award presentation itself.'
  rows.append((sid,x,[sid],'Portraits' if sid!='hooke' else 'Documents',dates[sid],caption))
 for key,title,subjects,category,date,caption in events:rows.append((key,bytitle[title],subjects,category,date,caption))
 dest=B/'sources/images/history';dest.mkdir(parents=True,exist_ok=True)
 def get(row):
  key,x,subjects,category,date,caption=row
  if x['issues']:raise ValueError((key,x['issues']))
  reuse=x['license']
  if not reuse and key in ('politzer','hawaii-1979'):reuse='AIP attribution permission (AIP copyright holder; not Creative Commons)'
  if not re.search(r'Public domain|CC BY|No restrictions|AIP attribution permission',reuse,re.I):raise ValueError((key,reuse))
  # Use the catalogue-supplied rendition URL, with no guessed private endpoints.
  url=x['image_url']; suffix='.png' if '.png' in url.lower() else '.jpg'
  f=dest/(key+suffix)
  if not f.exists():
   for attempt in range(4):
    try:
     with urlopen(Request(url,headers={'User-Agent':UA}),timeout=60) as response:data=response.read()
     with Image.open(__import__('io').BytesIO(data)) as im:
      if im.format not in ('JPEG','MPO','PNG','WEBP','TIFF'):raise ValueError('Unexpected image format: '+str(im.format))
     f.write_bytes(data);break
    except Exception:
     if attempt==3:raise
     time.sleep(2*(attempt+1))
  with Image.open(f) as im:dimensions=list(im.size)
  result={'id':key,'subjects':subjects,'category':category,'date_display':date,'caption':caption,
   'file':f.relative_to(B).as_posix(),'source_page':x['source_page'],'media_url':url,
   'catalogue_title':x['title'],'creator':x['creator'] or 'Not identified in the catalogue',
   'credit':x['credit'],'license':reuse,'license_url':x['license_url'],
   'catalogue_date_verbatim':x['date'],'dimensions':dimensions,'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),
   'changes':'Catalogue rendition copied without further cropping, retouching or colourization. Existing repository crops/restorations are identified in the caption.',
   'visual_check':'Pending contact-sheet inspection'}
  if 'AIP attribution' in reuse:result['permission_source']='https://commons.wikimedia.org/wiki/Template:AIP'
  if key=='nambu-nobel-2008':result['event_source']='https://news.uchicago.edu/story/media-advisory-nobel-prize-presentation-ceremony-yoichiro-nambu'
  return result
 with ThreadPoolExecutor(max_workers=3) as pool:images=list(pool.map(get,rows))
 ledger={'scope':'Illustration provenance only; no change to mathematical or chapter acceptance status.',
 'images':images,'link_only':[
 {'subject':'goldstone','source_page':'https://physics.mit.edu/faculty/jeffrey-goldstone/','reason':'Institutional portrait available to view; a sufficiently clear item-specific redistribution licence has not been established here.'},
 {'subject':'1927 Solvay group','source_page':'https://commons.wikimedia.org/wiki/File:Solvay_conference_1927.jpg','reason':'Active rights dispute for the Benjamin Couprie photograph; not redistributed. The gallery uses an independently sourced Ehrenfest photograph from 1930.'},
 {'subject':'Hooke portrait','reason':'The sitter in the often-used Portrait of a Mathematician is disputed; the authenticated 1665 instrument drawing is used instead.'}]}
 (B/'research/historical-image-ledger.json').write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

def figure(x,prefix='',compact=False):
 cls='historical-illustration'+(' portrait' if compact else '')
 return '<figure class="'+cls+'" id="image-'+x['id']+'"><a href="'+prefix+x['file']+'"><img loading="lazy" src="'+prefix+x['file']+'" alt="'+H(x['caption'],quote=True)+'"></a><figcaption>'+H(x['caption'])+'<br><span class="image-credit">'+H(x['creator'])+' · <a href="'+H(x['source_page'],quote=True)+'">Archive / catalogue</a> · '+('<a href="'+H(x['license_url'],quote=True)+'">'+H(x['license'])+'</a>' if x['license_url'] else H(x['license']))+'. <a href="'+prefix+'illustrated-history.html#'+x['id']+'">Provenance and related images</a>.</span></figcaption></figure>'

def build():
 ledger=json.loads((B/'research/historical-image-ledger.json').read_text(encoding='utf-8'));images=ledger['images'];byid={x['id']:x for x in images}
 css='''.historical-illustration{margin:2rem auto;padding:1rem;border:1px solid #455363;border-radius:8px;max-width:850px;background:#111a24}.historical-illustration img{display:block;width:auto;max-width:100%;max-height:620px;margin:auto;object-fit:contain}.historical-illustration.portrait{max-width:390px}.historical-illustration figcaption{font-size:.94rem;line-height:1.6;margin-top:.8rem}.historical-illustration figcaption:before{content:none}.image-credit{font-size:.83rem;color:#b2c1cd}.image-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,280px),1fr));gap:1rem}.image-card{padding:1rem;border:1px solid #455363;border-radius:8px;background:#111a24}.image-card img{height:270px;width:100%;object-fit:contain;background:#0a1018}.image-card h2{font-size:1.15rem}.image-card p{font-size:.93rem}.image-card .image-credit{overflow-wrap:anywhere}.image-controls{display:flex;gap:.7rem;flex-wrap:wrap;margin:1rem 0}.image-controls input,.image-controls select{background:#142231;color:#eef4fc;border:1px solid #687a8c;padding:.7rem;max-width:100%;font:inherit}.image-card[hidden]{display:none}'''
 (B/'historical-images.css').write_text(css+'\n',encoding='utf-8')
 cards=[]
 classical={p['id'] for p in roster if p['role']=='classical_prologue_brief'}
 # Keep the book's quantum focus: the brief classical predecessors come last.
 for x in sorted(images,key=lambda row:bool(set(row['subjects'])&classical)):
  links=[]
  for sid in x['subjects']:
   p=next(p for p in roster if p['id']==sid); target=p.get('manuscript') or ('lives/'+sid+'.html' if (B/'lives'/(sid+'.html')).exists() else '')
   if target:links.append('<a href="'+target+'">'+H(names[sid])+' biography</a>')
  card='<article class="image-card" id="'+x['id']+'" data-category="'+x['category']+'"><a href="'+x['file']+'"><img loading="lazy" src="'+x['file']+'" alt="'+H(x['caption'],quote=True)+'"></a><h2>'+H(' / '.join(names[s] for s in x['subjects']))+'</h2><p>'+H(x['caption'])+'</p><p class="image-credit">'+H(x['creator'])+'<br>'+H(x['license'])+' · <a href="'+H(x['source_page'],quote=True)+'">Catalogue and full credit</a>'
  if x['license_url']:card+=' · <a href="'+H(x['license_url'],quote=True)+'">Licence</a>'
  if x.get('event_source'):card+=' · <a href="'+x['event_source']+'">Event record</a>'
  if x.get('permission_source'):card+=' · <a href="'+x['permission_source']+'">Reproduction permission</a>'
  card+='</p><p>'+' · '.join(links)+'</p></article>';cards.append(card)
 gallery='''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>People and occasions: an illustrated history of quantum physics</title><link rel="stylesheet" href="book.css"><link rel="stylesheet" href="historical-images.css"></head><body><main><div class="eyebrow">The human record</div><h1>People and occasions</h1><p class="lead">Portraits, shared households, conference encounters and public recognition: authentic historical images beside the mathematical history.</p><nav><a href="index.html">Book home</a><a href="contents.html">All chapters</a><a href="history.html">Life stories</a><a href="historical-narrative.html">Historical narrative</a><a href="research/historical-image-ledger.json">Item-by-item provenance</a></nav><p>Dates below describe the original photograph or artwork where established. An upload date is not a photographic date. Painted portraits, restored reproductions, repository crops and uncertainty are identified explicitly. Click an image for the larger catalogue rendition; its source link supplies the original catalogue record. Creative Commons attribution and share-alike requirements continue to apply to the individual images.</p><div class="image-controls"><label>Find a person or occasion <input id="image-search" type="search" placeholder="Bohr, family, 1937…"></label><label>Show <select id="image-category"><option>All</option><option>Portraits</option><option>Families</option><option>Meetings</option><option>Prizes</option><option>Documents</option></select></label></div><p id="image-count" aria-live="polite"></p><div class="image-grid">'''+''.join(cards)+'''</div><section id="limits"><h2>Where the record requires restraint</h2><p><a href="https://physics.mit.edu/faculty/jeffrey-goldstone/">Jeffrey Goldstone’s institutional portrait</a> is linked rather than copied while item-specific redistribution permission remains unresolved. The 1927 Solvay group photograph is also linked in the provenance ledger rather than reproduced because its copyright status is disputed. The conference photograph here is Ehrenfest’s separate 1930 image.</p><p>No securely authenticated portrait of Robert Hooke is supplied here: his instrument drawing stands for his work without pretending to show his face. Family pictures are included where the catalogue identifies the relatives and permits reproduction; gaps are not filled with speculative identities or artificial reconstructions.</p><p>The photographs supplement the historical argument; they do not by themselves prove a friendship, rivalry, division of intellectual labour or causal influence. Those claims still depend on the letters, publications and historical scholarship cited in the biographies. Illustration work does not change the book’s outstanding mathematical or historical review tasks.</p></section></main><script>const cards=[...document.querySelectorAll('.image-card')],query=document.querySelector('#image-search'),category=document.querySelector('#image-category');function filter(){let n=0;for(const card of cards){card.hidden=!(card.textContent.toLowerCase().includes(query.value.toLowerCase())&&(category.value==='All'||card.dataset.category===category.value));if(!card.hidden)n++}document.querySelector('#image-count').textContent=n+' of '+cards.length+' images shown'}query.addEventListener('input',filter);category.addEventListener('change',filter);filter();</script></body></html>'''
 (B/'illustrated-history.html').write_text(gallery,encoding='utf-8')
 changes=[]
 for p in roster:
  sid=p['id'];path=B/'lives'/(sid+'.html')
  # Use the authoritative roster manuscript path, not a guessed slug.
  target=p.get('manuscript','').split('#')[0]
  if target.startswith('lives/'):path=B/target
  if not path.exists() or sid not in byid:continue
  text=path.read_text(encoding='utf-8');base=re.sub(r'<!-- historical-images:start -->.*?<!-- historical-images:end -->','',text,flags=re.S)
  block='<!-- historical-images:start -->'+figure(byid[sid],'../',True)
  for x in images:
   if sid in x['subjects'] and x['category']=='Families':block+=figure(x,'../')
  block+='<!-- historical-images:end -->'
  # Add after the opening lead without parsing or rewriting any TeX.
  m=re.search(r'<p\b[^>]*class=["\'][^"\']*lead[^"\']*["\'][^>]*>.*?</p>',base,re.S)
  if not m:raise ValueError('Missing lead: '+str(path))
  result=base[:m.end()]+block+base[m.end():]
  result=re.sub(r'<!-- historical-events:start -->.*?<!-- historical-events:end -->','',result,flags=re.S)
  occasions=[x for x in images if sid in x['subjects'] and x['category'] in ('Meetings','Prizes')]
  if occasions:
   extra='<!-- historical-events:start --><section><h2>Historical occasions in photographs</h2>'+''.join(figure(x,'../') for x in occasions)+'</section><!-- historical-events:end -->'
   result=result.replace('</main>',extra+'</main>',1)
  if 'historical-images.css' not in result:result=result.replace('</head>','<link rel="stylesheet" href="../historical-images.css"></head>',1)
  path.write_text(result,encoding='utf-8');changes.append(path.relative_to(B).as_posix())
 for rel in ('index.html','history.html','historical-narrative.html'):
  path=B/rel;text=path.read_text(encoding='utf-8')
  if 'href="illustrated-history.html"' not in text:text=text.replace('<nav>','<nav><a href="illustrated-history.html">Illustrated history: people and occasions</a>',1)
  if rel=='historical-narrative.html':
   text=re.sub(r'<!-- historical-images:start -->.*?<!-- historical-images:end -->','',text,flags=re.S)
   block='<!-- historical-images:start --><section id="historical-photo-interlude"><h2>Meetings and recognition in photographs</h2><p>These separate occasions span the social history of quantum theory. Their captions distinguish a scientific conference, a press appearance and a prize presentation.</p>'
   for key in ('bohr-einstein-1930','copenhagen-1937','hawaii-1979','nambu-nobel-2008','higgs','englert'):block+=figure(byid[key])
   block+='</section><!-- historical-images:end -->'
   text=text.replace('</main>',block+'</main>',1)
   if 'historical-images.css' not in text:text=text.replace('</head>','<link rel="stylesheet" href="historical-images.css"></head>',1)
  path.write_text(text,encoding='utf-8');changes.append(rel)
 # Inspection sheets are local working aids, never historical illustrations.
 for offset in range(0,len(images),12):
  subset=images[offset:offset+12];sheet=Image.new('RGB',(1200,360*((len(subset)+3)//4)),'white');draw=ImageDraw.Draw(sheet)
  for i,x in enumerate(subset):
   with Image.open(B/x['file']) as im:thumb=ImageOps.contain(im.convert('RGB'),(280,300))
   xx=(i%4)*300;yy=(i//4)*360;sheet.paste(thumb,(xx+(300-thumb.width)//2,yy));draw.text((xx+7,yy+305),x['id'],fill='black')
  sheet.save(C/f'contact-{offset//12+1}.jpg')
 print(json.dumps({'images':len(images),'biographies':len(changes)-3,'updated_pages':changes},ensure_ascii=True))

if __name__=='__main__':
 if '--download' in sys.argv:acquire()
 build()
