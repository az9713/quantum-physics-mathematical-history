"""Prepare, but never apply, a future navigation synchronization.

This dry-run accepts revised scientific bytes only after checking all three
existing navigation blocks against the last applied manifest. New canonical
supplements may have no blocks. It writes a separate proposal, preserving the
applied manifest and all chapter bytes. The separate apply script requires a fresh proposal, independent review and a coordinated writer hold.
"""
import html, json, re
from pathlib import Path
import chapter_navigation as n

applied=n.load_manifest()
oldrows={r['file']:r for r in applied['rows']}
external_path=n.ROOT/'research'/'chapter-navigation-external-blocks.json'
external_bytes=external_path.read_bytes() if external_path.exists() else b''
external=json.loads(external_bytes).get('files',{}) if external_bytes else {}
files=n.canonical(); names=n.titles(); titles={}
for key,path in files.items():
    if key[1] is not None:
        m=re.search(br'<title(?:\s[^>]*)?>(.*?)</title\s*>',path.read_bytes(),re.I|re.S)
        if not m: raise ValueError('Missing title: '+path.name)
        titles[key]=' '.join(html.unescape(m.group(1).decode('utf8')).split())
        if not titles[key]: raise ValueError('Empty title: '+path.name)
removed=sorted(set(oldrows)-{p.name for p in files.values()})
if removed: raise ValueError('Previously applied chapter removed: '+', '.join(removed))
rows=[]
for key,path in sorted(files.items(),key=lambda t:(t[0][0],t[0][1] or 0)):
    raw=path.read_bytes(); prior=oldrows.get(path.name)
    if prior:
        try: science,variants=n.strip_known(raw,prior)
        except ValueError as ex: raise ValueError(path.name+': '+str(ex)) from ex
    else:
        if any(a in raw or b in raw for a,b in n.MARK.values()):
            known=external.get(path.name)
            if not known or n.digest(raw)!=known['raw_sha256']: raise ValueError('Unrecognized or changed author navigation: '+path.name)
            science,variants=n.strip_known(raw,known)
            if n.digest(science)!=known['science_sha256']: raise ValueError('Author science hash mismatch: '+path.name)
        else: science=raw; variants={}
    bs=n.blocks(key,files,names,titles); candidate=n.inject(science,bs)
    # If the intended template is unchanged, retain the exact live bytes,
    # including any accepted CRLF variant. Never normalize an author's page.
    if prior and all(bs[k].decode('utf8')==prior['blocks'][k] for k in n.KINDS): candidate=raw
    candidate_row={'blocks':{k:v.decode('utf8') for k,v in bs.items()}}
    recovered,_=n.strip_known(candidate,candidate_row)
    if recovered!=science: raise AssertionError('Round-trip failure: '+path.name)
    rows.append({'file':path.name,'current_sha256':n.digest(raw),
      'science_sha256':n.digest(science),'candidate_sha256':n.digest(candidate),
      'unchanged':candidate==raw,'new_file':prior is None,'nav_eol_variants':variants,
      'blocks':{k:v.decode('utf8') for k,v in bs.items()}})
proposal={'status':'PROPOSAL ONLY: no chapter HTML modified; separate coordinated apply requires review',
  'applied_manifest_sha256':n.digest(n.MANIFEST.read_bytes()),
  'audit_sha256':n.digest(n.AUDIT.read_bytes()),
  'external_blocks_sha256':n.digest(external_bytes) if external_bytes else None,
  'index_sha256':n.digest((n.ROOT/'index.html').read_bytes()),'css_sha256':n.digest(n.CSS.read_bytes()),
  'count':len(rows),'unchanged_count':sum(r['unchanged'] for r in rows),'rows':rows}
out=n.ROOT/'research'/'chapter-navigation-sync-proposal.json'
out.write_text(json.dumps(proposal,indent=2,ensure_ascii=False)+'\n',encoding='utf8')
print(json.dumps({k:v for k,v in proposal.items() if k!='rows'},indent=2))
