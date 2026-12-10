"""Acquire public IA journal masters and exact original extracts for C42.

Only download files explicitly listed without a private flag. No borrowing,
encrypted derivative or authentication bypass. Search printed OCR to locate
the original first folio, then extract the stated page range for image review.
"""
from pathlib import Path
import urllib.request
import json
import hashlib
import re
import fitz
R=Path(__file__).resolve().parents[1]
D=R/'research/ch42-sources';D.mkdir(exist_ok=True)
jobs=[('jp1928','zeitschrift-fuer-physik-a-atoms-and-nuclei_1928_47',151,173,'quantenelektrodynamik'),('hp1929i','zeitschrift-fuer-physik-a-atoms-and-nuclei_1929_56',1,61,'quantendynamik'),('hp1930ii','sim_zeitschrift-fuer-physik-a-atoms-and-nuclei_zeitschrift-fuer-physik_1930_59',168,190,'quantentheorie')]
records=[]
def get(url,timeout=60):
    req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'})
    with urllib.request.urlopen(req,timeout=timeout) as r:return r.read(),r.url
for name,identifier,first,last,key in jobs:
    item={'id':name,'ia_identifier':identifier,'printed_range':[first,last],'edition':'original German journal requested'}
    try:
        meta,_=get('https://archive.org/metadata/'+identifier)
        m=json.loads(meta);item['metadata_title']=m.get('metadata',{}).get('title')
        files=[f for f in m.get('files',[]) if f['name'].endswith('.pdf') and not f.get('private') and 'encrypted' not in f['name']]
        if not files:raise ValueError('No public unencryptedPDF in metadata')
        f=next((f for f in files if f['name']==identifier+'.pdf'),files[0])
        master=D/(name+'-volume.pdf')
        url='https://archive.org/download/'+identifier+'/'+f['name']
        if not master.exists():
            data,final=get(url,timeout=120)
            if not data.startswith(b'%PDF'):raise ValueError('NonPDF download')
            master.write_bytes(data)
        item.update(url=url,master_path=str(master.relative_to(R)),master_sha256=hashlib.sha256(master.read_bytes()).hexdigest())
        doc=fitz.open(master)
        hits=[]
        for i,page in enumerate(doc):
            text=re.sub(r'[^a-z0-9]','',page.get_text().lower())
            if key in text and (('jordan' in text and 'pauli' in text) if name=='jp1928' else ('heisenberg' in text and 'pauli' in text)):
                hits.append({'pdf_index':i,'text_start':page.get_text()[:700]})
        item['candidate_first_folios']=hits[:15]
        # Avoid automatic title-only extraction: an index or second installment
        # could also match. Author verifies the first folio before extraction.
        item['pdf_pages']=len(doc)
    except Exception as e:item['error']=str(e)
    records.append(item)
    (R/'research/ch42-source-acquisition.json').write_text(json.dumps(records,indent=2,ensure_ascii=False),encoding='utf-8')
    print(json.dumps(item,ensure_ascii=True),flush=True)
