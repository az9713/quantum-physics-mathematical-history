from html.parser import HTMLParser
from pathlib import Path
import re

HTML = Path(__file__).resolve().parents[1] / 'chapters' / 'ch07-s01.html'
class Audit(HTMLParser):
    def __init__(self):
        super().__init__(); self.in_body=False; self.in_script=False
        self.inline=0; self.display=0; self.unbalanced=[]; self.raw_tex=[]
    def handle_starttag(self,tag,attrs):
        if tag=='body': self.in_body=True
        if tag=='script': self.in_script=True
    def handle_endtag(self,tag):
        if tag=='body': self.in_body=False
        if tag=='script': self.in_script=False
    def handle_data(self,text):
        if not self.in_body or self.in_script: return
        self.inline += text.count("\\(")
        self.display += text.count("\\[")
        if text.count("\\(") != text.count("\\)"):
            self.unbalanced.append(text[:180])
        plain=text
        for left,right in (("\\(","\\)"),("\\[","\\]")):
            while left in plain:
                start=plain.find(left); end=plain.find(right,start+len(left))
                if end<0: break
                plain=plain[:start]+plain[end+len(right):]
        if re.search(r"\\[A-Za-z]+",plain): self.raw_tex.append(plain[:180])

a=Audit(); a.feed(HTML.read_text(encoding='utf-8'))
print({'inline_math_nodes':a.inline,'display_math_nodes':a.display,'unbalanced_nodes':a.unbalanced,'raw_tex_outside_math':a.raw_tex})
if a.unbalanced or a.raw_tex: raise SystemExit(1)
