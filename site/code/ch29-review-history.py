"""Reconstruct reviewed C29 bytes from the five history-only changes, in memory."""
from pathlib import Path
import hashlib,re
b=(Path(__file__).resolve().parents[1]/'chapters/ch29.html').read_bytes()
s=b.decode().replace('paper received in July 1927','July 1927 paper').replace('adjacent paper received in October 1927','adjacent October 1927 paper')
s=re.sub('the original volume 44 contents, p. V .*?publicly available.', 'this conflicting metadata is not used to invent a public-availability day.',s)
s=re.sub('4 October 1927. The original volume 45 contents, p. VII .*?day of public availability.', '4 October 1927; publisher issue November 1927.',s)
s=re.sub(' The original volume 45 contents, p. VII .*?these inspected pages.', '',s)
assert hashlib.sha256(b).hexdigest()=='c7f7b095f80d0a431f58aa29f072f9167c26d0d6fb554c9bd82daffffc3ca963'
assert hashlib.sha256(s.encode()).hexdigest()=='f62b356d54c2edbb62c01d4717054cf1064fa74af893b79fff701863b76b79d8'
print(len(b),hashlib.sha256(b).hexdigest(),len(s.encode()),hashlib.sha256(s.encode()).hexdigest())
print([i for i,(a,c) in enumerate(zip(b.decode().splitlines(),s.splitlines()),1) if a!=c])
