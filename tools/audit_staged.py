"""Audit the explicit public Git index without echoing sensitive contents."""
from pathlib import Path
import subprocess,hashlib,json,re
R=Path(__file__).resolve().parents[1]
rows=subprocess.check_output(['git','ls-files','--stage','-z'],cwd=R).split(b'\0')
allowed_roots={'.github','site','tools','assets','release'}
allowed_files={'.gitignore','.gitattributes','README.md','PUBLICATION.md','ATTRIBUTIONS.md'}
errors=[];total=0;count=0
for row in rows:
 if not row:continue
 meta,path=row.split(b'\t',1);mode,digest,stage=meta.split()
 rel=path.decode('utf-8');p=R/rel;parts=Path(rel).parts
 if rel not in allowed_files and parts[0] not in allowed_roots:errors.append({'file':rel,'issue':'outside explicit public allowlist'})
 if any(x in parts for x in ('.codex','Default','Sessions','Local Storage','__pycache__')):errors.append({'file':rel,'issue':'private/profile artifact'})
 raw=p.read_bytes();total+=len(raw);count+=1
 actual=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
 if actual!=digest.decode():errors.append({'file':rel,'issue':'Git index differs from verified working bytes'})
 if p.suffix.lower() in ('.html','.md','.json','.js','.css','.py','.svg','.yaml','.yml','.csv','.txt'):
  text=raw.decode('utf-8-sig')
  if re.search(r'[A-Za-z]:[\\/]+Users[\\/]+[A-Za-z0-9_.-]+',text,re.I):errors.append({'file':rel,'issue':'private user home path'})
  for pat in (r'gh[pousr]_[A-Za-z0-9]{30,}',r'github_pat_[A-Za-z0-9_]{40,}',r'AKIA[0-9A-Z]{16}',r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----'):
   if re.search(pat,text):errors.append({'file':rel,'issue':'credential-shaped value'})
email=subprocess.check_output(['git','config','user.email'],cwd=R,text=True).strip()
assert email=='565379+az9713@users.noreply.github.com'
result={'result':'PASS' if not errors else 'FAIL','staged_files':count,'staged_MB':round(total/1024**2,2),
 'author_identity':'az9713 / GitHub noreply','errors':errors,
 'scope':'Public paths, index byte identity and credential/home-path patterns; not scientific acceptance.'}
print(json.dumps(result,indent=2))
if errors:raise SystemExit(1)
