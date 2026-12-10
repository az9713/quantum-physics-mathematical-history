from pathlib import Path
p=Path('book/chapters/ch01-s01.html')
s=p.read_text(encoding='utf-8')
s=s.replace('<figcaption>Figure S01.1. Modern schematic', '<figcaption>Modern schematic')
s=s.replace('The vertical scale is (U/\\varepsilon); time is scaled by (\\varepsilon/v), where (v&gt;0) is the constant absorption rate. The two displayed emissions at (2\\varepsilon) are selected illustrative events', 'The vertical scale is \\(U/\\varepsilon\\); time is scaled by \\(\\varepsilon/v\\), where \\(v&gt;0\\) is the constant absorption rate. The two displayed emissions at \\(2\\varepsilon\\) are selected illustrative events')
assert '<figcaption>Modern schematic' in s and 'scale is \\(U/\\varepsilon\\)' in s
p.write_text(s,encoding='utf-8')
print('fixed caption delimiters')
