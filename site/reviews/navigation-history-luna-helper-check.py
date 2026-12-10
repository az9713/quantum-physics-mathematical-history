from __future__ import annotations
from pathlib import Path
import hashlib, json, sys

BOOK=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(BOOK/'research'))
import chapter_navigation as nav
import review_hashes as review

manifest=nav.load_manifest()
rows={r['file']:r for r in manifest['rows']}
result={'cases':{}}
for name in ('ch01-s01.html','ch65-s02.html'):
    path=BOOK/'chapters'/name
    binding=review.binding(path)
    assert len(binding['raw_sha256'])==64
    assert len(binding['navigation_stripped_sha256'])==64
    assert len(set(binding['nav_eol_variants'].values()))>0
    assert review.matches(path,binding['raw_sha256'])
    assert review.matches(path,binding['navigation_stripped_sha256'])
    assert not review.matches(path,'0'*64)
    result['cases'][name]=binding

name='ch01.html'; path=BOOK/'chapters'/name; raw=path.read_bytes(); row=rows[name]
science,variants=nav.strip_known(raw,row)
assert set(variants)==set(nav.KINDS)
for bad in (raw+b'<!-- CHAPTER-NAV:top:BEGIN -->',
            raw.replace(row['blocks']['top'].encode('utf8'),b'broken block',1)):
    try: nav.strip_known(bad,row)
    except ValueError: pass
    else: raise AssertionError('helper accepted duplicate or altered navigation')
result['adversarial_duplicate_rejected']=True
result['adversarial_modified_block_rejected']=True
result['mixed_block_eol_policy']='accept complete LF or CRLF blocks; reject malformed/mixed template bytes'
out=BOOK/'reviews'/'navigation-history-luna-helper-check.json'
out.write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf8')
print(json.dumps(result,indent=2,ensure_ascii=False))
