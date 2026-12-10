"""Repair the documented escaped-delimiter loss in the inherited C16 opening."""
from pathlib import Path
import re

path = Path(__file__).resolve().parents[1] / 'chapters/ch16.html'
text = path.read_text('utf-8')
if 'id="hydrogen"' in text:
    raise SystemExit('Final C16 already repaired. This one-time migration is disabled; run ch16-html-audit.py instead.')
opening, later = text.split('<h2 id="cross-section">', 1)
# Work only outside existing MathJax math and tags, keeping proof parentheses.
parts = re.split(r'(\\\[.*?\\\]|\\\(.*?\\\)|<[^>]*>)', opening, flags=re.S)
repaired = []
for i in range(0, len(parts), 2):
    fragment = parts[i]
    stack = []
    pairs = []
    for j, char in enumerate(fragment):
        if char == '(':
            stack.append(j)
        elif char == ')' and stack:
            start = stack.pop()
            if not stack:
                pairs.append((start, j + 1))
    for start, end in reversed(pairs):
        content = fragment[start + 1:end - 1]
        if '\\' in content or re.fullmatch(r'[A-Za-z](?:_[A-Za-z0-9]+)?', content):
            repaired.append(content)
            fragment = fragment[:start] + r'\(' + content + r'\)' + fragment[end:]
    parts[i] = fragment
opening = ''.join(parts)
# A formerly escaped closing delimiter could survive after its opener was lost.
opening = opening.replace(r'(L^2\)', r'\(L^2\)')
opening = re.sub(r'(?<![\\A-Za-z])qquad\b', r'\\qquad', opening)
opening = re.sub(r'(?<![\\A-Za-z])quad\b', r'\\quad', opening)
opening = opening.replace(r'\q\quad', r'\qquad')
opening = opening.replace(r'\(L^2\\)', r'\(L^2\)')
opening = opening.replace(r'\,dt\\)', r'\,dt\)')
opening = opening.replace(r'\(z\notin[0,\infty\))', r'\(z\notin[0,\infty)\)')
opening = opening.replace(r'\([0,\infty\))', r'\([0,\infty)\)')
manual = ['e^{ikr}', 'e^{-ikr}', 'L^2', 'H_0+V', 'D(H_0)', '1/r',
          'z-H_0', '1/|x-y|', 'i0', '(z-H_0)^{-1}', 'p=0',
          'g_k^+*q', 'O(r^{-2})', 'q(x)', 'y=x', 'e^{ikr}/r', 'C^2',
          'x=rn', 'n,y', '1/|rn-y|=1/r+O(a/r^2)', 'w(y)',
          'g_k^+(x-y)', 'O(R^{-1})', 'ik', 'O(R^{-2})', 'O(R^{-3})',
          'V(x)', 'N+1', 'I-K_k', 'x=0', 'R_0(z)=(z-H_0)^{-1}']
for expr in manual:
    opening = opening.replace('(' + expr + ')', r'\(' + expr + r'\)')
# A replacement can encounter an already delimited singleton; deduplicate it.
opening = opening.replace(r'\\(', r'\(').replace(r'\\)', r'\)')
text = opening + '<h2 id="cross-section">' + later
text = text.replace('ch05.html#rutherford"', 'ch05.html#rutherford-law"')
path.write_text(text, encoding='utf-8')
print('Repaired inline math regions:', len(repaired))
print('Remaining unescaped opening parentheses in opening prose:')
for block in re.findall(r'<p>(.*?)</p>', opening, re.S):
    block = re.sub(r'\\\(.*?\\\)|\\\[.*?\\\]', '', block, flags=re.S)
    if '(' in block:
        print(re.sub('<[^>]*>', '', block))
