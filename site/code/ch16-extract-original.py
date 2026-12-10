"""Extract Born's original article from a read-only shared IA volume master."""
from pathlib import Path
import fitz
import json
import hashlib
import re

root = Path(__file__).resolve().parents[1]
master = root / 'sources/primary/ch17_zphys38_volume.pdf'
doc = fitz.open(master)
candidates = []
for i, page in enumerate(doc):
    t = page.get_text()
    if '803' in t[:150] and ('Born' in t or 'Sto' in t):
        candidates.append({'pdf_index':i,'text':t[:1200]})
print(json.dumps({'master_pages':len(doc),'candidate_starts':candidates},ensure_ascii=False,indent=2))
assert len(candidates)==1
start = candidates[0]['pdf_index']
assert '827' in doc[start+24].get_text()[:120]
out = fitz.open()
out.insert_pdf(doc, from_page=start, to_page=start+24)
path = root / 'research/ch16-sources/born1926b-original-german.pdf'
out.save(path)
(root/'research/ch16-sources/born1926b-original-german.txt').write_text(
    '\n'.join(f'---ORIGINAL PAGE {803+i}---\n'+p.get_text() for i,p in enumerate(out)),encoding='utf-8')
for i in range(len(out)):
    out[i].get_pixmap(matrix=fitz.Matrix(1.35,1.35)).save(root/'research'/f'ch16-born-original-{803+i}.png')
provenance = {'master':str(master.relative_to(root)),'master_sha256':hashlib.sha256(master.read_bytes()).hexdigest(),
              'article':str(path.relative_to(root)),'article_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
              'original_pages':[803,827],'master_pdf_pages_1based':[start+1,start+25],
              'url':'https://archive.org/download/zeitschrift-fuer-physik-a-atoms-and-nuclei_1926_38/zeitschrift-fuer-physik-a-atoms-and-nuclei_1926_38.pdf',
              'edition':'original German journal; article extract from whole-volume master; master unchanged'}
# Also identify the four-page Wentzel paper from the separately acquired master.
wentzel_master = root/'sources/primary/ch17_zphys40_volume.pdf'
wd = fitz.open(wentzel_master)
wc = []
for i,p in enumerate(wd):
    t=p.get_text()
    if '590' in t[:200] and 'Wentzel' in t and 'Bemerk' in t:
        wc.append(i)
if len(wc)==1:
    startw=wc[0]
    wout=fitz.open()
    wout.insert_pdf(wd,from_page=startw,to_page=startw+3)
    wp=root/'research/ch16-sources/wentzel1926-original.pdf'
    wout.save(wp)
    for i,p in enumerate(wout):
        p.get_pixmap(matrix=fitz.Matrix(1.4,1.4)).save(root/'research'/f'ch16-wentzel-{590+i}.png')
    (root/'research/ch16-sources/wentzel1926-original.txt').write_text('\n'.join(p.get_text() for p in wout),encoding='utf-8')
    provenance['wentzel']={'master':str(wentzel_master.relative_to(root)),
       'master_sha256':hashlib.sha256(wentzel_master.read_bytes()).hexdigest(),
       'path':str(wp.relative_to(root)),'sha256':hashlib.sha256(wp.read_bytes()).hexdigest(),
       'master_pdf_pages_1based':[startw+1,startw+4],
       'url':'https://archive.org/download/zeitschrift-fuer-physik-a-atoms-and-nuclei_1927_40/zeitschrift-fuer-physik-a-atoms-and-nuclei_1927_40.pdf'}
else:
    provenance['wentzel_candidates']=wc
(root/'research/ch16-original-extraction.json').write_text(json.dumps(provenance,indent=2),encoding='utf-8')
print(json.dumps(provenance,indent=2))
