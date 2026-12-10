"""Mechanical figure-scroll wrappers; no chapter prose generated."""
from pathlib import Path
import re
p=Path(__file__).resolve().parents[1]/'chapters/ch27.html'
s=p.read_text(encoding='utf-8')
style='<style>.figure-scroll{max-width:100%;overflow-x:auto}@media(max-width:640px){.figure-scroll img{width:1000px;max-width:none}}@media print{.figure-scroll{overflow:visible}.figure-scroll img{width:100%;max-width:100%}}</style>'
if 'class="figure-scroll"' not in s:
    s=s.replace('<script>window.MathJax',style+'<script>window.MathJax',1)
    s=re.sub(r'(<figure[^>]*>)(<img[^>]*>)(<figcaption>)',r'\1<div class="figure-scroll">\2</div>\3',s)
p.write_text(s,encoding='utf-8')
