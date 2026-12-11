"""Curate catalogue-identified historical images; never infer sitters from faces.

Research metadata is a local cache. The public ledger records each selected
object, its reproduction terms, date uncertainty and downloaded-byte digest.
Run with --download to acquire the explicitly selected objects, then run
without arguments to place the images inside the existing book text.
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
 {'subject':'1927 Solvay group','source_page':'https://commons.wikimedia.org/wiki/File:Solvay_conference_1927.jpg','reason':'Active rights dispute for the Benjamin Couprie photograph; not redistributed. The book uses an independently sourced Ehrenfest photograph from 1930.'},
 {'subject':'Hooke portrait','reason':'The sitter in the often-used Portrait of a Mathematician is disputed; the authenticated 1665 instrument drawing is used instead.'}]}
 (B/'research/historical-image-ledger.json').write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

def build():
 from embed_history import build as embed
 embed()

if __name__=='__main__':
 if '--download' in sys.argv:acquire()
 build()
