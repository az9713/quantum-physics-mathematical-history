from pathlib import Path
import re

names = '''fixed-cutoff-routing-root nested-kernels-root sector-bridge-blocks cycle-rank-powercount tree-polynomial laminar-zero-defect converter-defect-identity converter-conservation nested-converter-model nested-mixed-derivative unicyclic-converter-exponents gaussian-converter-derivative aligned-decorated-prefix aligned-decorated-overall no-pivot-family-closure interior-family-closure quotient-1pi-lift contraction-degree quotient-adjusted-degree quotient-family-closure minimax-induction-measure minimal-set-forest-partition minimax-coefficient-factorization coefficient-scale-transfer minimax-prefix-inequality strong-induction-synthesis'''.split()
for name in names:
    root = Path('book/research')
    p = root / (f'b12-{name}.md' if name.endswith('-root') else f'b12-{name}-work.md')
    text = p.read_text(encoding='utf8')
    print(f'\n{name}:')
    for para in text.split('\n\n'):
        if re.search(r'not yet|unproved|pending|working proof|conditional|remain open|does not', para, re.I):
            print('  ' + re.sub(r'\s+', ' ', para)[:240])
