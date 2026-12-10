"""Additional documentary sources; no assumption that a fetched URL is a PDF."""
from pathlib import Path
import urllib.request
import hashlib
import json
import fitz
ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'research/ch41-sources'
jobs=[
('bergmann-brunings1949','https://link.aps.org/pdf/10.1103/RevModPhys.21.480','original journal paper'),
('anderson-bergmann1951','https://link.aps.org/pdf/10.1103/PhysRev.83.1018','original journal paper'),
('bergmann-brunings1949-reprint','https://edition-open-sources.org/media/sources/10/35/sources10chap33.pdf','2018sourcebook reprint, separately labeled'),
]
records=[]
for name,url,edition in jobs:
    item={'id':name,'requested_url':url,'edition':edition}
    try:
        req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'})
        with urllib.request.urlopen(req,timeout=30) as r:data=r.read();item['final_url']=r.url
        if not data.startswith(b'%PDF'):raise ValueError('NonPDF response; not technical inspection')
        f=DEST/(name+'.pdf');f.write_bytes(data);doc=fitz.open(f)
        item.update(path=str(f.relative_to(ROOT)),pages=len(doc),sha256=hashlib.sha256(data).hexdigest())
        (DEST/(name+'.txt')).write_text('\n'.join(f'---PDF PAGE{i+1}---\n'+p.get_text() for i,p in enumerate(doc)),encoding='utf-8')
        for i in range(min(2,len(doc))):doc[i].get_pixmap(matrix=fitz.Matrix(1.2,1.2)).save(ROOT/'research'/f'ch41-{name}-p{i+1}.png')
    except Exception as e:item['error']=str(e)
    records.append(item)
    print(json.dumps(item))
(ROOT/'research/ch41-more-source-acquisition.json').write_text(json.dumps(records,indent=2),encoding='utf-8')
