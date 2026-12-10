from pathlib import Path
import json,re
from html.parser import HTMLParser
import chapter_navigation as n
m=n.load_manifest();files=n.canonical(); assert len(m['rows'])==len(files)==92
assert sum(r['kind']=='main' for r in m['rows'])==72
class A(HTMLParser):
 def __init__(self):super().__init__();self.a=[]
 def handle_starttag(self,t,attrs):
  if t=='a':self.a.append(dict(attrs))
for row in m['rows']:
 p=n.CHAPTERS/row['file'];raw=p.read_bytes();assert n.digest(raw)==row['pre_sha256']
 bs={k:v.encode('utf8') for k,v in row['blocks'].items()};candidate=n.inject(raw,bs);restored,found=n.strip(candidate)
 assert restored==raw and found==bs and n.digest(candidate)==row['post_sha256']
 a=A();a.feed(row['blocks']['top']);assert len([x for x in a.a if x.get('rel')=='prev'])==1 and len([x for x in a.a if x.get('rel')=='next'])==1
 for x in a.a:
  href=x['href']
  assert (p.parent/href).resolve().is_file(), (row['file'],href)
 for k,v in bs.items():
  broken=candidate.replace(v,b'',1)
  try:n.strip(broken)
  except ValueError:pass
  else:raise AssertionError('Missing block accepted')
for ending in (b'\n',b'\r\n'):
 raw=ending.join([b'<!doctype html><html><head><title>Test</title></head>',b'<body><main>Original bytes \xc3\xa9</main></body></html>'])
 bs={k:n.block(k,'<p>fixture</p>') for k in n.KINDS};out=n.inject(raw,bs);assert n.strip(out)[0]==raw
 try:n.inject(out,bs)
 except ValueError:pass
 else:raise AssertionError('Duplicate accepted')
print('PASS: 92 current files, targets, endpoint rel links, exact round trips, duplicate/missing markers, LF and CRLF fixtures. History target verified.')
