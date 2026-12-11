"""Check the illustration ledger and preservation of existing biography text."""
from pathlib import Path
import hashlib,json,re,subprocess
from PIL import Image
from bs4 import BeautifulSoup
R=Path(__file__).resolve().parents[1];S=R/'site'
ledger=json.loads((S/'research/historical-image-ledger.json').read_text(encoding='utf-8'))
images=ledger['images'];assert len(images)==49
for row in images:
 p=S/row['file'];assert hashlib.sha256(p.read_bytes()).hexdigest()==row['sha256'],row['id']
 with Image.open(p) as im:assert list(im.size)==row['dimensions'],row['id']
 assert row['source_page'].startswith('https://') and row['license'] and 'inspected' in row['visual_check']
def plain(text):
 text=text.replace('\r\n','\n')
 text=re.sub(r'<!-- (?:historical-images|historical-events|inline-history):start -->.*?<!-- (?:historical-images|historical-events|inline-history):end -->','',text,flags=re.S)
 return BeautifulSoup(text,'html.parser').get_text(' ',strip=True)
placements=json.loads((S/'research/historical-image-placements.json').read_text(encoding='utf-8'))['placements']
assert {p['image'] for p in placements}=={x['id'] for x in images}
preserved=[];biographies=[]
for rel in sorted({p['reader'] for p in placements}):
 path=S/rel
 current=path.read_text(encoding='utf-8')
 assert '<!-- inline-history:start -->' in current,rel
 old=subprocess.check_output(['git','show','3664167:site/'+rel],cwd=R).decode('utf-8-sig')
 assert plain(old)==plain(current),path.name
 preserved.append(rel)
 if rel.startswith('lives/'):biographies.append(path.name)
assert len(biographies)==33
report={'result':'PASS','new_historical_images':len(images),'biography_texts_preserved':biographies,
 'placement_mode':'Embedded in the book prose; no separate illustrated edition.',
 'inline_placements':len(placements),'reader_texts_preserved':preserved,
 'categories':{c:sum(x['category']==c for x in images) for c in sorted({x['category'] for x in images})},
 'checks':['Each downloaded image hash and pixel dimensions match the public ledger.',
 'All 49 renditions visually inspected in five local contact sheets; identities follow catalogue records.',
 'All 49 images used within the existing book text.',
 'Existing chapter, prologue, narrative and biography text unchanged after removing explicitly marked image insertions.'],
 'limitations':['Goldstone portrait linked to MIT rather than redistributed.',
 'Disputed 1927 Couprie Solvay photograph not redistributed.',
 'No authenticated Hooke portrait asserted; instrument drawing used.',
 'No new independent scientific or historical chapter acceptance claimed.']}
(R/'release/illustrated-history.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))
