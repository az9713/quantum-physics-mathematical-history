"""Manually reconcile an interrupted sync, under a coordinated full-writer hold.

The journal and snapshots support checks after ordinary process exceptions; they
are not power-loss durable. After abrupt termination/system loss a human must
first review the journal, snapshots and all external state. This script refuses
any unknown state and does not promise crash-safe or concurrent recovery.
"""
import json,os,tempfile,re
import chapter_navigation as n
jpath=n.ROOT/'research'/'chapter-navigation-sync-journal.json'
proposal_path=n.ROOT/'research'/'chapter-navigation-sync-proposal.json'
external_path=n.ROOT/'research'/'chapter-navigation-external-blocks.json'
failure=n.ROOT/'research'/'chapter-navigation-sync-partial.json'
if not jpath.is_file():raise SystemExit('No interrupted-sync journal')
journal_bytes=jpath.read_bytes();j=json.loads(journal_bytes)
if j.get('status') not in ('IN PROGRESS','COMMITTED'):raise SystemExit('Invalid sync journal status')
committed=j['status']=='COMMITTED';canonical={p.name:p for p in n.canonical().values()}
sha_re=re.compile(r'[0-9a-f]{64}\Z')
def validhash(x):return isinstance(x,str) and bool(sha_re.fullmatch(x))
for k in ('previous_manifest_sha256','successor_manifest_sha256','previous_audit_sha256','successor_audit_sha256','proposal_sha256','index_sha256','css_sha256'):
 if not validhash(j.get(k)):raise SystemExit('Invalid journal metadata hash: '+k)
for k in ('external_blocks_sha256','failure_before_sha256','failure_success_sha256','partial_record_sha256'):
 if j.get(k) is not None and not validhash(j[k]):raise SystemExit('Invalid optional journal hash: '+k)
def checkitems(key):
 items=j.get(key)
 if not isinstance(items,list) or any(not isinstance(x,dict) for x in items):raise SystemExit('Invalid journal '+key)
 names=[x.get('file') for x in items]
 if any(not isinstance(x,str) or x not in canonical or not n.FILE_RE.fullmatch(x) for x in names) or len(names)!=len(set(names)):raise SystemExit('Invalid or duplicate journal chapter')
 if any(canonical[x].resolve().parent!=n.CHAPTERS.resolve() for x in names):raise SystemExit('Journal path escapes chapter directory')
 if any(not validhash(x.get(k)) for x in items for k in ('before_sha256','after_sha256')):raise SystemExit('Invalid page hash')
 return {x['file']:x for x in items}
allpages=checkitems('all_pages');entries=checkitems('entries')
if set(allpages)!=set(canonical):raise SystemExit('Canonical chapter set changed; no recovery writes')
if any(name not in allpages or allpages[name]!=item for name,item in entries.items()):raise SystemExit('Journal entries inconsistent with all_pages')
if {name for name,item in allpages.items() if item['before_sha256']!=item['after_sha256']}!=set(entries):raise SystemExit('Journal changed-page list incomplete')
def optional_hash(path):return n.digest(path.read_bytes()) if path.exists() else None
def external_check():
 if n.digest(proposal_path.read_bytes())!=j['proposal_sha256'] or n.digest((n.ROOT/'index.html').read_bytes())!=j['index_sha256'] or n.digest(n.CSS.read_bytes())!=j['css_sha256'] or optional_hash(external_path)!=j.get('external_blocks_sha256') or jpath.read_bytes()!=journal_bytes or set(p.name for p in n.canonical().values())!=set(allpages):raise RuntimeError('External state or journal changed; no further recovery writes')
external_check()
prior=failure.read_bytes() if failure.exists() else None;prior_hash=n.digest(prior) if prior is not None else None
permitted={j.get('failure_before_sha256')}
if committed:permitted.add(j.get('failure_success_sha256'))
elif j.get('partial_record_sha256') is not None:permitted.add(j['partial_record_sha256'])
if prior_hash not in permitted:raise SystemExit('Failure-record state changed; manual reconciliation required')
def snap(sha):
 p=n.BACKUPS/(sha+'.bin');data=p.read_bytes()
 if n.digest(data)!=sha:raise ValueError('Snapshot corrupt: '+sha)
 return data
ops=[]
for name,item in allpages.items():
 p=canonical[name];current=p.read_bytes();h=n.digest(current)
 if h not in (item['before_sha256'],item['after_sha256']) or (committed and h!=item['after_sha256']):raise SystemExit('Chapter conflict; no recovery writes: '+name)
 if not committed and h==item['after_sha256'] and item['before_sha256']!=item['after_sha256']:ops.append((p,current,snap(item['before_sha256'])))
for path,old_key,new_key in ((n.MANIFEST,'previous_manifest_sha256','successor_manifest_sha256'),(n.AUDIT,'previous_audit_sha256','successor_audit_sha256')):
 current=path.read_bytes();h=n.digest(current)
 if h not in (j[old_key],j[new_key]) or (committed and h!=j[new_key]):raise SystemExit('Metadata conflict; no recovery writes: '+path.name)
 if not committed and h==j[new_key] and j[old_key]!=j[new_key]:ops.append((path,current,snap(j[old_key])))
# Only after complete read-only validation may the old record be archived.
if prior is not None:
 archive=n.BACKUPS/(n.digest(prior)+'.bin')
 if not archive.exists():
  fd,tmp=tempfile.mkstemp(prefix='.chapter-nav-snapshot-',suffix='.tmp',dir=n.BACKUPS)
  try:
   with os.fdopen(fd,'wb') as f:f.write(prior);f.flush();os.fsync(f.fileno())
   try:os.link(tmp,archive)
   except FileExistsError:
    if archive.read_bytes()!=prior:raise RuntimeError('Failure-record snapshot mismatch')
  finally:
   if os.path.exists(tmp):os.unlink(tmp)
 elif archive.read_bytes()!=prior:raise RuntimeError('Failure-record snapshot mismatch')
for p,current,raw in ops:
 external_check()
 if (failure.read_bytes() if failure.exists() else None)!=prior or p.read_bytes()!=current:raise SystemExit('Concurrent edit; stop recovery: '+p.name)
 fd,tmp=tempfile.mkstemp(prefix='.chapter-nav-recovery-',suffix='.tmp',dir=p.parent)
 try:
  with os.fdopen(fd,'wb') as f:f.write(raw)
  if p.read_bytes()!=current:raise RuntimeError('Concurrent change before restore: '+p.name)
  os.replace(tmp,p)
 finally:
  if os.path.exists(tmp):os.unlink(tmp)
 if p.read_bytes()!=raw:raise RuntimeError('Restore read-back mismatch: '+p.name)
external_check()
record=(json.dumps({'status':'COMMITTED SYNC CLEANUP COMPLETE' if committed else 'RESOLVED BY RECOVERY','prior_record_sha256':prior_hash},indent=2)+'\n').encode('utf8')
fd,tmp=tempfile.mkstemp(prefix='.chapter-nav-record-',suffix='.tmp',dir=failure.parent)
try:
 with os.fdopen(fd,'wb') as f:f.write(record)
 if (failure.read_bytes() if failure.exists() else None)!=prior:raise RuntimeError('Failure record changed concurrently')
 os.replace(tmp,failure)
finally:
 if os.path.exists(tmp):os.unlink(tmp)
jpath.unlink()
print('Committed sync cleanup complete.' if committed else f'Recovered {len(ops)} known candidate files; no unknown state overwritten.')
