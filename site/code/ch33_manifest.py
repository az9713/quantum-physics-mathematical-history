"""Hash only C33-owned/prefixed artifacts; no other chapter edits."""
from pathlib import Path
import hashlib,json
B=Path(__file__).resolve().parents[1]
out=B/'research/ch33-manifest.json'
paths=[B/'chapters/ch33.html']
for directory in ['research','code','figures']:
    paths.extend((B/directory).glob('ch33*'))
items=[]
for p in sorted(set(paths)):
    if not p.is_file() or p==out:continue
    items.append({'path':str(p.relative_to(B)).replace('\\','/'),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
out.write_text(json.dumps(items,indent=2),encoding='utf-8')
print(json.dumps({'files':len(items),'html_sha256':hashlib.sha256((B/'chapters/ch33.html').read_bytes()).hexdigest()},indent=2))
