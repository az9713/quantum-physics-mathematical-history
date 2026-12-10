"""Review bindings across the independently audited navigation-only insertion.

Never discard arbitrary HTML. Only exact recorded navigation blocks, or their
whole-block CRLF equivalents, may be removed. Actual scientific edits still need
their own review hash.
"""
from pathlib import Path
from functools import lru_cache
import hashlib,json
import chapter_navigation as navigation

def sha(raw):return hashlib.sha256(raw).hexdigest()

@lru_cache(maxsize=1)
def manifest():
    if not navigation.MANIFEST.exists():return {}
    return {r['file']:r for r in navigation.load_manifest()['rows']}

def binding(path):
    path=Path(path).resolve();raw=path.read_bytes();digest=sha(raw)
    result={'raw_sha256':digest,'review_hash_candidates':[digest]}
    if path.parent!=navigation.CHAPTERS.resolve():return result
    row=manifest().get(path.name)
    if row is None:return result
    science=raw;variants={}
    for kind in navigation.KINDS:
        template=row['blocks'][kind].encode('utf-8')
        if b'\r' in template:raise ValueError('Unexpected CR in approved navigation template')
        forms={'LF':template,'CRLF':template.replace(b'\n',b'\r\n')}
        counts={name:science.count(block) for name,block in forms.items()}
        if sum(counts.values())!=1:
            raise ValueError('Unknown, missing or repeated navigation block: '+path.name+' '+kind)
        variant=next(name for name,count in counts.items() if count==1)
        science=science.replace(forms[variant],b'',1);variants[kind]=variant
    if any(a in science or b in science for a,b in navigation.MARK.values()):
        raise ValueError('Extra navigation marker: '+path.name)
    core=sha(science)
    result.update(navigation_stripped_sha256=core,nav_eol_variants=variants,
                  navigation_manifest='research/chapter-navigation-manifest.json',
                  navigation_review='reviews/navigation-history-luna.md')
    if core not in result['review_hash_candidates']:result['review_hash_candidates'].append(core)
    return result

def matches(path,report_text):
    text=report_text.casefold()
    return any(h in text for h in binding(path)['review_hash_candidates'])
