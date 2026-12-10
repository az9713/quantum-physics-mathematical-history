from pathlib import Path
import re,hashlib
s=Path('book/research/ch62-s01-flow.svg').read_text();arrows=re.findall(r'<path d="M([\d.]+) [\d.]+ L([\d.]+) [\d.]+" marker-end="url\(#arrow\)"',s);print('SVG sha256',hashlib.sha256(Path('book/research/ch62-s01-flow.svg').read_bytes()).hexdigest(),'arrows',arrows)
lo=80+650*(23/120)/.9;hi=80+650*(5/8)/.9
for a,b in arrows:
 a=float(a);b=float(b);print('arrow',a,b,'valid',((a<b and b<lo) or (lo<a and b<a and b>lo and a<hi) or (hi<a<b)))
