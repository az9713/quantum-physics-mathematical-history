"""Acquire identified public primary papers and record editions/access honestly."""
from pathlib import Path
import urllib.request
import hashlib
import json
import re
import fitz

root = Path(__file__).resolve().parents[1]
dest = root/'research/ch41-sources'
dest.mkdir(exist_ok=True)
jobs = [
 ('dirac1933-original','https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/abs/homogeneous-variables-in-classical-dynamics/FF4936EEDF8D99032359B743DA4008A9','original journal paper requested'),
 ('dirac1950-publisher','https://www.cambridge.org/core/journals/canadian-journal-of-mathematics/article/generalized-hamiltonian-dynamics/F4C30A59B59BEE09E9CB6F07377B8BD3','original journal paper'),
 ('dirac1951-original','https://www.cambridge.org/core/services/aop-cambridge-core/content/view/E17F213F85E3377BC2EBB3A1E0876BC8/S0008414X00030716a.pdf/the-hamiltonian-form-of-field-dynamics.pdf','original journal paper'),
 ('dirac1950-sourcebook','https://eos.mpiwg-berlin.mpg.de/media/sources/10/36/sources10chap34.pdf','scholarly2018 sourcebook reprint; not original edition'),
 ('dirac1958-original','https://royalsocietypublishing.org/doi/pdf/10.1098/rspa.1958.0141','original journal paper requested; access not assumed'),
 ('dirac1958-publisher-alternate','https://royalsocietypublishing.org/rspa/article-pdf/246/1246/326/51102/rspa.1958.0141.pdf','original journal paper alternate publisher route'),
 ('dirac1964-lecture1-ucsd','https://courses.physics.ucsd.edu/2016/Fall/physics200a/Dirac%20Lecture%201.pdf','University course scan of Lecture1; edition to be inspected, not assumed1964original'),
]
records=[]


def retrieve(url):
    req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'})
    with urllib.request.urlopen(req,timeout=30) as response:
        return response.read(),response.url,response.headers.get('Content-Type')


for name,url,edition in jobs:
    item={'id':name,'requested_url':url,'edition':edition}
    try:
        data,final,typ=retrieve(url)
        item.update(final_url=final,content_type=typ)
        if not data.startswith(b'%PDF'):
            text=data.decode('utf-8',errors='replace')
            (dest/(name+'.html')).write_text(text,encoding='utf-8')
            links=re.findall(r'(?:citation_pdf_url[^>]*content=|href=)["\']([^"\']+\.pdf[^"\']*)',text)
            item['pdf_links']=links[:8]
            candidate=next((s for s in links if '/content/view/' in s or s.startswith('https://www.cambridge.org')),None)
            if candidate:
                if candidate.startswith('/'):
                    candidate='https://www.cambridge.org'+candidate
                data,final,typ=retrieve(candidate.replace('&amp;','&'))
                item.update(final_url=final,content_type=typ)
        if data.startswith(b'%PDF'):
            path=dest/(name+'.pdf')
            path.write_bytes(data)
            doc=fitz.open(path)
            item.update(path=str(path.relative_to(root)),pages=len(doc),sha256=hashlib.sha256(data).hexdigest())
            (dest/(name+'.txt')).write_text('\n'.join(f'---PDF PAGE {i+1}---\n'+p.get_text() for i,p in enumerate(doc)),encoding='utf-8')
            for i in range(min(len(doc),3)):
                doc[i].get_pixmap(matrix=fitz.Matrix(1.3,1.3)).save(root/'research'/f'ch41-{name}-p{i+1}.png')
        else:
            item['access_limit']='No PDF acquired; HTML is not original technical inspection.'
    except Exception as error:
        item['error']=str(error)
    records.append(item)
    print(json.dumps(item))
(root/'research/ch41-source-acquisition.json').write_text(json.dumps(records,indent=2),encoding='utf-8')
