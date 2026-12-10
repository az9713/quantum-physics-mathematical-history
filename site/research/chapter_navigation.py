"""Byte-preserving, static chapter navigation. No rendering or network access."""
from __future__ import annotations
import hashlib, html, json, re
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHAPTERS = ROOT / 'chapters'
MANIFEST = ROOT / 'research' / 'chapter-navigation-manifest.json'
AUDIT = ROOT / 'research' / 'chapter-navigation-audit.json'
CSS = ROOT / 'chapter-navigation.css'
BACKUPS = ROOT / 'research' / 'chapter-navigation-snapshots'
FILE_RE = re.compile(r'ch(\d{2})(?:-s(\d{2}))?\.html\Z')
HEAD = re.compile(br'</head\s*>', re.I)
MAIN = re.compile(br'<main(?:\s[^>]*)?>', re.I)
ENDMAIN = re.compile(br'</main\s*>', re.I)
KINDS = ('head', 'top', 'bottom')
MARK = {k: (f'<!-- CHAPTER-NAV:{k}:BEGIN -->'.encode(), f'<!-- CHAPTER-NAV:{k}:END -->'.encode()) for k in KINDS}

def digest(data: bytes) -> str: return hashlib.sha256(data).hexdigest()

class Titles(HTMLParser):
    def __init__(self): super().__init__(convert_charrefs=True); self.target=None; self.text=[]; self.found={}
    def handle_starttag(self, tag, attrs):
        if tag=='a':
            href=dict(attrs).get('href',''); m=re.fullmatch(r'chapters/ch(\d{2})\.html',href)
            if m: self.target=int(m.group(1)); self.text=[]
    def handle_data(self,data):
        if self.target is not None: self.text.append(data)
    def handle_endtag(self,tag):
        if tag=='a' and self.target is not None:
            text=' '.join(''.join(self.text).split()); n=self.target
            # Select actual descriptive contents links, not generic navigation links.
            m=re.match(r'^(?:Chapter\s+)?(\d+)\s*[·.:–—-]\s*(.+)$',text,re.I)
            if m and int(m.group(1))==n and m.group(2): self.found.setdefault(n,m.group(2))
            self.target=None;self.text=[]

def titles():
    p=Titles(); p.feed((ROOT/'index.html').read_text(encoding='utf-8-sig'))
    missing=[n for n in range(1,73) if n not in p.found]
    if missing: raise ValueError(f'Index lacks descriptive titles for chapters {missing}')
    return p.found

def canonical():
    result={}
    for p in CHAPTERS.iterdir():
        m=FILE_RE.fullmatch(p.name)
        if m and p.is_file():
            n=int(m.group(1)); s=int(m.group(2)) if m.group(2) else None
            if not 1<=n<=72 or s==0: raise ValueError(f'Unexpected canonical filename {p.name}')
            result[(n,s)]=p
    for n in range(1,73):
        if (n,None) not in result: raise ValueError(f'Missing main chapter {n}')
    return result

def e(s): return html.escape(str(s),quote=True)
def anchor(href,label,role='',rel=''):
    cl=f' class="{role}"' if role else ''
    rr=f' rel="{rel}"' if rel else ''
    return f'<a{cl}{rr} href="{e(href)}">{e(label)}</a>'

def block(kind,inner):
    a,b=MARK[kind];return b'\n'+a+b'\n'+inner.encode('utf-8')+b'\n'+b+b'\n'

def blocks(key, files, names, supplement_titles):
    n,s=key; parent=f'ch{n:02d}.html'; group=sorted(x[1] for x in files if x[0]==n and x[1] is not None)
    links=[]; supp_links=[]
    if s is None:
        links.append(anchor(f'ch{n-1:02d}.html' if n>1 else '../index.html',f'Previous · Chapter {n-1}: {names[n-1]}' if n>1 else 'Previous · Index',rel='prev'))
    elif group.index(s)>0:
        prev=group[group.index(s)-1]; links.append(anchor(f'ch{n:02d}-s{prev:02d}.html',f'Previous · {supplement_titles[(n,prev)]}',rel='prev'))
    else: links.append(anchor(parent,f'Previous · Chapter {n}: {names[n]}',rel='prev'))
    links.append(anchor('../index.html','Index',role='chapter-nav-index'))
    links.append(anchor('../history.html','History & lives',role='chapter-nav-index'))
    if s is not None: links.append(anchor(parent,f'Parent: chapter {n}',role='chapter-nav-index'))
    else:
        for supp in group: supp_links.append(anchor(f'ch{n:02d}-s{supp:02d}.html',f'Supplement · {supplement_titles[(n,supp)]}'))
    if s is not None and group.index(s)+1<len(group):
        nxt=group[group.index(s)+1]; links.append(anchor(f'ch{n:02d}-s{nxt:02d}.html',f'Next · {supplement_titles[(n,nxt)]}',role='chapter-nav-next',rel='next'))
    else: links.append(anchor(f'ch{n+1:02d}.html' if n<72 else '../index.html',f'Next · Chapter {n+1}: {names[n+1]}' if n<72 else 'Next · Index',role='chapter-nav-next',rel='next'))
    nav=''.join(links)
    if supp_links: nav+='<div class="chapter-nav-supplements">'+''.join(supp_links)+'</div>'
    head=block('head','<link rel="stylesheet" href="../chapter-navigation.css">')
    return {'head':head,'top':block('top',f'<nav class="chapter-nav" aria-label="Chapter navigation, beginning">{nav}</nav>'),'bottom':block('bottom',f'<nav class="chapter-nav" aria-label="Chapter navigation, end">{nav}</nav>')}

def inject(data, bs):
    if any(a in data or b in data for a,b in MARK.values()):raise ValueError('Existing navigation marker: refusing duplicate injection')
    for pat,label in ((HEAD,'head'),(MAIN,'main start'),(ENDMAIN,'main end')):
        if len(list(pat.finditer(data)))!=1: raise ValueError(f'Expected one {label}')
    # Insert from the end backwards so offsets remain valid.
    ops=[(HEAD.search(data).start(),bs['head']),(MAIN.search(data).end(),bs['top']),(ENDMAIN.search(data).start(),bs['bottom'])]
    for pos,content in sorted(ops,reverse=True): data=data[:pos]+content+data[pos:]
    return data

def strip(data):
    found={}
    for kind,(a,b) in MARK.items():
        if data.count(a)!=1 or data.count(b)!=1: raise ValueError(f'Expected exactly one {kind} block')
        start=data.index(a); end=data.index(b,start)+len(b)
        # Generator owns one LF on each outer edge. No surrounding original bytes are consumed.
        if start<1 or data[start-1:start]!=b'\n' or data[end:end+1]!=b'\n': raise ValueError(f'Bad {kind} boundary')
        found[kind]=data[start-1:end+1];data=data[:start-1]+data[end+1:]
    return data,found

def make_manifest():
    files=canonical(); names=titles(); rows=[]
    supplement_titles={}
    for key,p in files.items():
        if key[1] is not None:
            match=re.search(br'<title(?:\s[^>]*)?>(.*?)</title\s*>',p.read_bytes(),re.I|re.S)
            if not match: raise ValueError(f'Missing supplement title: {p.name}')
            supplement_titles[key]=' '.join(html.unescape(match.group(1).decode('utf8')).split())
            if not supplement_titles[key]: raise ValueError(f'Empty supplement title: {p.name}')
    if not CSS.is_file(): raise ValueError('Missing chapter-navigation.css')
    # history hub is being built concurrently; its existence is checked again on apply.
    for key,p in sorted(files.items(),key=lambda t:(t[0][0],t[0][1] or 0)):
        old=p.read_bytes(); bs=blocks(key,files,names,supplement_titles); new=inject(old,bs); recovered,actual=strip(new)
        if recovered!=old or actual!=bs: raise AssertionError(f'Byte recovery failed: {p.name}')
        rows.append({'file':p.name,'kind':'main' if key[1] is None else 'supplement','chapter':key[0],'supplement':key[1],
          'pre_sha256':digest(old),'post_sha256':digest(new),'science_sha256':digest(recovered),
          'pre_bytes':len(old),'post_bytes':len(new),'blocks':{k:v.decode('utf8') for k,v in bs.items()}})
    return {'version':1,'index_sha256':digest((ROOT/'index.html').read_bytes()),'css_sha256':digest(CSS.read_bytes()),'history_target_exists':(ROOT/'history.html').is_file(),'count':len(rows),'main_count':72,'supplement_count':len(rows)-72,'rows':rows}

def strip_known(data, row):
    """Strip exact recorded blocks, accepting whole-block LF or CRLF only."""
    result=data; variants={}
    for kind in KINDS:
        template=row['blocks'][kind].encode('utf8')
        if b'\r' in template: raise ValueError('Unexpected CR in recorded template')
        forms={'LF':template, 'CRLF':template.replace(b'\n',b'\r\n')}
        counts={v:result.count(b) for v,b in forms.items()}
        if sum(counts.values())!=1: raise ValueError('Unknown or duplicated '+kind+' navigation template')
        variant=next(v for v,c in counts.items() if c==1)
        result=result.replace(forms[variant],b'',1); variants[kind]=variant
    if any(a in result or b in result for a,b in MARK.values()):
        raise ValueError('Extra navigation marker')
    return result,variants

def inspect(path, manifest):
    path=Path(path); row=next((x for x in manifest['rows'] if x['file']==path.name),None)
    if row is None:raise ValueError('File not in manifest')
    data=path.read_bytes();base,variants=strip_known(data,row)
    return {'file':path.name,'actual_raw_sha256':digest(data),'navigation_stripped_sha256':digest(base),
      'expected_template':True,'nav_eol_variants':variants,'matches_original_science':digest(base)==row['pre_sha256'],
      'matches_injected_candidate':digest(data)==row['post_sha256']}

def load_manifest(path=MANIFEST): return json.loads(Path(path).read_text(encoding='utf-8-sig'))
