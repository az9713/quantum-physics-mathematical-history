r"""Static local-link and actual \(...\)/\[...\] audit for C16."""
from pathlib import Path
from bs4 import BeautifulSoup
import re
import json

base = Path(__file__).resolve().parents[1]
path = base / 'chapters/ch16.html'
text = path.read_text('utf-8')
soup = BeautifulSoup(text, 'html.parser')
for node in soup(['script', 'style']):
    node.decompose()
plain = soup.get_text()
stack = []
errors = []
for match in re.finditer(r'\\[()\[\]]', plain):
    token = match.group()
    if token in (r'\(', r'\['):
        if stack:
            errors.append(['nested', plain[max(0, match.start()-110):match.start()+110]])
        stack.append(token)
    elif not stack:
        errors.append(['unmatched_close', plain[max(0, match.start()-110):match.start()+110]])
    else:
        opened = stack.pop()
        if (opened, token) not in ((r'\(', r'\)'), (r'\[', r'\]')):
            errors.append(['mismatched', opened, token])
if stack:
    errors.append(['unclosed', stack])
links = []
for node in soup.select('[href], [src]'):
    ref = node.get('href') or node.get('src')
    if re.match(r'^[a-z]+:', ref):
        continue
    file, _, anchor = ref.partition('#')
    target = (path.parent / file).resolve() if file else path
    if not target.exists():
        links.append(['missing_file', ref])
    elif anchor and target.suffix == '.html':
        ids = BeautifulSoup(target.read_text('utf-8'), 'html.parser').select('[id]')
        if anchor not in {n['id'] for n in ids}:
            links.append(['missing_anchor', ref])
print(json.dumps({'math_errors': errors, 'local_link_errors': links,
                  'inline_count': plain.count(r'\('), 'display_count': plain.count(r'\[')}, indent=2))
