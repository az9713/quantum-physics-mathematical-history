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
 text=re.sub(r'<!-- historical-(?:images|events):start -->.*?<!-- historical-(?:images|events):end -->','',text,flags=re.S)
 return BeautifulSoup(text,'html.parser').get_text(' ',strip=True)
biographies=[]
for path in sorted((S/'lives').glob('*.html')):
 current=path.read_text(encoding='utf-8')
 if '<!-- historical-images:start -->' not in current:continue
 old=subprocess.check_output(['git','show','3664167:site/lives/'+path.name],cwd=R).decode('utf-8-sig')
 assert plain(old)==plain(current),path.name
 biographies.append(path.name)
assert len(biographies)==33
report={'result':'PASS','new_historical_images':len(images),'biography_texts_preserved':biographies,
 'categories':{c:sum(x['category']==c for x in images) for c in sorted({x['category'] for x in images})},
 'checks':['Each downloaded image hash and pixel dimensions match the public ledger.',
 'All 49 renditions visually inspected in five local contact sheets; identities follow catalogue records.',
 'Existing biography text unchanged after removing explicitly marked illustration additions.'],
 'limitations':['Goldstone portrait linked to MIT rather than redistributed.',
 'Disputed 1927 Couprie Solvay photograph not redistributed.',
 'No authenticated Hooke portrait asserted; instrument drawing used.',
 'No new independent scientific or historical chapter acceptance claimed.']}
(R/'release/illustrated-history.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))
