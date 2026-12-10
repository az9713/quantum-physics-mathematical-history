"""Idempotent author formatting safeguards for directly written HTML."""
from pathlib import Path
import re
p=Path(__file__).resolve().parents[1]/'chapters/ch36.html'
s=p.read_text('utf8')
s=s.replace('<body><main class="chapter">','<body data-chapter="36"><main>\n<nav><a href="../index.html">Book home</a><a href="ch22.html#permutations">Exchange projectors</a><a href="ch28.html#magnon">Spin waves</a><a href="ch29.html#interactions">Pair interactions</a></nav>')
s=s.replace('A prime on the product in the next formula omits the indicated root. ','')
s=s.replace('The two left products in (36.28) and (36.29), when written as interaction ratios for a fixed pair','The spin-charge and charge-spin factors in (36.28) and (36.29), for a fixed pair')
s=s.replace('=\\sum_{i<j}', '=\\sum_{i&lt;j}')
s=re.sub(r'\\\(.*?\\\)|\\\[.*?\\\]',lambda m:m.group().replace('<','&lt;').replace('>','&gt;').replace('&','&amp;').replace('&amp;lt;','&lt;').replace('&amp;gt;','&gt;').replace('&amp;amp;','&amp;'),s,flags=re.S)
p.write_text(s,'utf8')
