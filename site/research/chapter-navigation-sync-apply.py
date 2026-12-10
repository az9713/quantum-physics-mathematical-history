"""Coordinated navigation sync apply. Requires reviewed, fresh proposal and writer hold.

This script is deliberately NOT called by the proposal tool. It changes only
navigation blocks and refuses any mismatch. Prior evidence and both raw/science
bytes are retained as content-addressed, non-renderable snapshots. A coordinator
must hold chapter, index, CSS, proposal, manifest, audit, canonical file-set, journal and failure-record writers throughout preflight and replacement. This provides checked process-exception recovery only; power loss or abrupt termination requires manual reconciliation and is not claimed crash-durable.
"""
import hashlib, html, json, os, re, tempfile
from html.parser import HTMLParser
from pathlib import Path
import chapter_navigation as n

proposal_path=n.ROOT/'research'/'chapter-navigation-sync-proposal.json'
proposal_bytes=proposal_path.read_bytes();proposal=json.loads(proposal_bytes)
manifest_bytes=n.MANIFEST.read_bytes(); audit_bytes=n.AUDIT.read_bytes(); old=json.loads(manifest_bytes)
oldrows={r['file']:r for r in old['rows']}; files=n.canonical()
external_path=n.ROOT/'research'/'chapter-navigation-external-blocks.json'
external_bytes=external_path.read_bytes() if external_path.exists() else b''
external=json.loads(external_bytes).get('files',{}) if external_bytes else {}
if (n.digest(external_bytes) if external_bytes else None)!=proposal.get('external_blocks_sha256'):raise SystemExit('Author block record changed: replan')
if n.digest(audit_bytes)!=proposal['audit_sha256']:raise SystemExit('Applied audit changed: replan')
if n.digest(manifest_bytes)!=proposal['applied_manifest_sha256']: raise SystemExit('Applied manifest changed: replan')
if n.digest((n.ROOT/'index.html').read_bytes())!=proposal['index_sha256'] or n.digest(n.CSS.read_bytes())!=proposal['css_sha256']: raise SystemExit('Index or CSS changed: replan')
if not (n.ROOT/'history.html').is_file(): raise SystemExit('History hub missing')
if {p.name for p in files.values()}!={r['file'] for r in proposal['rows']}: raise SystemExit('Canonical files changed: replan')
class IndexLinks(HTMLParser):
 def __init__(self):super().__init__();self.hrefs=set()
 def handle_starttag(self,tag,attrs):
  if tag=='a': self.hrefs.add(dict(attrs).get('href',''))
idx=IndexLinks();idx.feed((n.ROOT/'index.html').read_text(encoding='utf-8-sig'))
for key,p in files.items():
 if p.name not in oldrows and 'chapters/'+p.name not in idx.hrefs:raise SystemExit('New supplement missing from index: '+p.name)
names=n.titles(); titles={}
for key,p in files.items():
 if key[1] is not None:
  m=re.search(br'<title(?:\s[^>]*)?>(.*?)</title\s*>',p.read_bytes(),re.I|re.S)
  if not m: raise SystemExit('Missing title: '+p.name)
  titles[key]=' '.join(html.unescape(m.group(1).decode('utf8')).split())
rows_by_name={r['file']:r for r in proposal['rows']}; candidates=[]; manifest_rows=[]
failure=n.ROOT/'research'/'chapter-navigation-sync-partial.json'
failure_before=failure.read_bytes() if failure.exists() else None
if failure_before is not None:
 try: status=json.loads(failure_before).get('status','')
 except Exception: raise SystemExit('Unparseable prior sync failure record')
 if status.startswith('PARTIAL'): raise SystemExit('Unresolved prior partial sync requires recovery')
# Full read-only preflight, including new target and unchanged scientific bytes.
for key,p in sorted(files.items(),key=lambda t:(t[0][0],t[0][1] or 0)):
 row=rows_by_name[p.name];raw=p.read_bytes();prior=oldrows.get(p.name)
 if n.digest(raw)!=row['current_sha256']:raise SystemExit('Chapter changed since proposal: '+p.name)
 if prior: science,_=n.strip_known(raw,prior)
 else:
  if any(a in raw or b in raw for a,b in n.MARK.values()):
   known=external.get(p.name)
   if not known or n.digest(raw)!=known['raw_sha256']:raise SystemExit('Unrecognized or changed author markers: '+p.name)
   science,_=n.strip_known(raw,known)
   if n.digest(science)!=known['science_sha256']:raise SystemExit('Author science hash mismatch: '+p.name)
  else: science=raw
 bs=n.blocks(key,files,names,titles)
 if {k:v.decode('utf8') for k,v in bs.items()}!=row['blocks']:raise SystemExit('Proposal template mismatch: '+p.name)
 candidate=n.inject(science,bs)
 if prior and all(bs[k].decode('utf8')==prior['blocks'][k] for k in n.KINDS): candidate=raw
 if n.digest(science)!=row['science_sha256'] or n.digest(candidate)!=row['candidate_sha256']:raise SystemExit('Proposal hash mismatch: '+p.name)
 check,_=n.strip_known(candidate,{'blocks':row['blocks']})
 if check!=science:raise SystemExit('Science round-trip failed: '+p.name)
 candidates.append((p,raw,science,candidate))
 manifest_rows.append({'file':p.name,'kind':'main' if key[1] is None else 'supplement','chapter':key[0],'supplement':key[1],
  'pre_sha256':n.digest(science),'science_sha256':n.digest(science),'post_sha256':n.digest(candidate),
  'pre_bytes':len(science),'post_bytes':len(candidate),'blocks':row['blocks']})
# Before any chapter replacement retain previous evidence and exact raw/science.
n.BACKUPS.mkdir(parents=True,exist_ok=True)
def snapshot(data):
 path=n.BACKUPS/(n.digest(data)+'.bin')
 if path.exists():
  if path.read_bytes()!=data:raise RuntimeError('Snapshot corruption')
  return
 fd,tmp=tempfile.mkstemp(prefix='.chapter-nav-snapshot-',suffix='.tmp',dir=n.BACKUPS)
 try:
  with os.fdopen(fd,'wb') as f:f.write(data);f.flush();os.fsync(f.fileno())
  try:os.link(tmp,path)
  except FileExistsError:
   if path.read_bytes()!=data:raise RuntimeError('Snapshot collision or corruption')
 finally:
  if os.path.exists(tmp):os.unlink(tmp)
for data in [manifest_bytes,audit_bytes,proposal_bytes]+([external_bytes] if external_bytes else [])+([failure_before] if failure_before is not None else []):snapshot(data)
for _,raw,science,_ in candidates:snapshot(raw);snapshot(science)
def write_record(path,data,expected):
 current=path.read_bytes() if path.exists() else None
 if current!=expected:raise RuntimeError('Failure record changed concurrently')
 fd,tmp=tempfile.mkstemp(prefix='.chapter-nav-record-',suffix='.tmp',dir=path.parent)
 try:
  with os.fdopen(fd,'wb') as f:f.write(data)
  if (path.read_bytes() if path.exists() else None)!=expected:raise RuntimeError('Failure record changed before replace')
  os.replace(tmp,path)
 finally:
  if os.path.exists(tmp):os.unlink(tmp)

# A recheck of the entire set catches edits while snapshots were being written.
if (failure.read_bytes() if failure.exists() else None)!=failure_before or (external_path.read_bytes() if external_path.exists() else b'')!=external_bytes or proposal_path.read_bytes()!=proposal_bytes or n.MANIFEST.read_bytes()!=manifest_bytes or n.AUDIT.read_bytes()!=audit_bytes:raise SystemExit('Evidence changed before writes')
if n.digest((n.ROOT/'index.html').read_bytes())!=proposal['index_sha256'] or n.digest(n.CSS.read_bytes())!=proposal['css_sha256']:raise SystemExit('Index/CSS changed before writes')
for p,raw,_,_ in candidates:
 if p.read_bytes()!=raw:raise SystemExit('Concurrent chapter change before writes: '+p.name)
changed=[p.name for p,raw,_,candidate in candidates if raw!=candidate]
new={'version':2,'previous_manifest_sha256':n.digest(manifest_bytes),'index_sha256':proposal['index_sha256'],
 'css_sha256':proposal['css_sha256'],'original_css_sha256':old.get('original_css_sha256',old['css_sha256']),
 'current_css_sha256':proposal['css_sha256'],'history_target_exists':True,'count':len(manifest_rows),
 'main_count':72,'supplement_count':len(manifest_rows)-72,'rows':manifest_rows}
new_bytes=(json.dumps(new,indent=2,ensure_ascii=False)+'\n').encode('utf8')
audit={'status':'SYNC APPLIED AND BYTE-VERIFIED','previous_manifest_sha256':n.digest(manifest_bytes),
 'manifest_sha256':n.digest(new_bytes),'proposal_sha256':n.digest(proposal_bytes),
 'changed_files':changed,'count':len(candidates),'current_css_sha256':proposal['css_sha256']}
audit_new_bytes=(json.dumps(audit,indent=2)+'\n').encode('utf8')
snapshot(new_bytes);snapshot(audit_new_bytes)
success_record=(json.dumps({'status':'RESOLVED BY SUCCESSFUL SYNC','prior_record_sha256':n.digest(failure_before),'successful_manifest_sha256':n.digest(new_bytes)},indent=2)+'\n').encode('utf8') if failure_before is not None else None
done=[];committed=False
journal_path=n.ROOT/'research'/'chapter-navigation-sync-journal.json'
if journal_path.exists():raise SystemExit('Existing journal requires recovery before sync')
journal={'status':'IN PROGRESS','previous_manifest_sha256':n.digest(manifest_bytes),
 'previous_audit_sha256':n.digest(audit_bytes),'successor_manifest_sha256':n.digest(new_bytes),'successor_audit_sha256':n.digest(audit_new_bytes),'proposal_sha256':n.digest(proposal_bytes),
 'index_sha256':proposal['index_sha256'],'css_sha256':proposal['css_sha256'],
 'external_blocks_sha256':n.digest(external_bytes) if external_bytes else None,
 'failure_before_sha256':n.digest(failure_before) if failure_before is not None else None,
 'failure_success_sha256':n.digest(success_record) if success_record is not None else None,
 'all_pages':[{'file':p.name,'before_sha256':n.digest(raw),'after_sha256':n.digest(candidate)} for p,raw,_,candidate in candidates],
 'entries':[{'file':p.name,'before_sha256':n.digest(raw),'after_sha256':n.digest(candidate)} for p,raw,_,candidate in candidates if raw!=candidate]}
fd,tmp=tempfile.mkstemp(prefix='.chapter-nav-journal-',suffix='.tmp',dir=journal_path.parent)
try:
 with os.fdopen(fd,'wb') as f:f.write((json.dumps(journal,indent=2)+'\n').encode('utf8'))
 os.replace(tmp,journal_path)
finally:
 if os.path.exists(tmp):os.unlink(tmp)
try:
 for p,raw,science,candidate in candidates:
  if candidate==raw:continue
  if p.read_bytes()!=raw:raise RuntimeError('Concurrent chapter change: '+p.name)
  fd,tmp=tempfile.mkstemp(prefix='.chapter-nav-sync-',suffix='.tmp',dir=p.parent)
  try:
   with os.fdopen(fd,'wb') as f:f.write(candidate)
   if p.read_bytes()!=raw:raise RuntimeError('Concurrent change before replace: '+p.name)
   os.replace(tmp,p)
  finally:
   if os.path.exists(tmp):os.unlink(tmp)
  if p.read_bytes()!=candidate:raise RuntimeError('Post-write mismatch: '+p.name)
  done.append(p.name)
 # Verify every final file before binding the new evidence.
 if n.digest((n.ROOT/'index.html').read_bytes())!=proposal['index_sha256'] or n.digest(n.CSS.read_bytes())!=proposal['css_sha256'] or (failure.read_bytes() if failure.exists() else None)!=failure_before:raise RuntimeError('Index, CSS or failure record changed before metadata commit')
 if (external_path.read_bytes() if external_path.exists() else b'')!=external_bytes or proposal_path.read_bytes()!=proposal_bytes or n.MANIFEST.read_bytes()!=manifest_bytes or n.AUDIT.read_bytes()!=audit_bytes:raise RuntimeError('Evidence changed before metadata commit')
 for p,_,_,candidate in candidates:
  if p.read_bytes()!=candidate:raise RuntimeError('Final verification mismatch: '+p.name)
 for path,data,expected_prior in ((n.MANIFEST,new_bytes,manifest_bytes),(n.AUDIT,audit_new_bytes,audit_bytes)):
  fd,tmp=tempfile.mkstemp(prefix='.chapter-nav-meta-',suffix='.tmp',dir=path.parent)
  try:
   with os.fdopen(fd,'wb') as f:f.write(data)
   if (external_path.read_bytes() if external_path.exists() else b'')!=external_bytes or proposal_path.read_bytes()!=proposal_bytes or path.read_bytes()!=expected_prior:raise RuntimeError('Evidence changed before replace: '+path.name)
   os.replace(tmp,path)
  finally:
   if os.path.exists(tmp):os.unlink(tmp)
 if n.MANIFEST.read_bytes()!=new_bytes or n.AUDIT.read_bytes()!=audit_new_bytes:raise RuntimeError('Successor metadata read-back mismatch')
 # The process-level marker defines the checked commit point; it is not power-loss durable.
 journal_committed=dict(journal,status='COMMITTED')
 journal_raw=(json.dumps(journal,indent=2)+'\n').encode('utf8')
 fd,tmp=tempfile.mkstemp(prefix='.chapter-nav-journal-',suffix='.tmp',dir=journal_path.parent)
 try:
  with os.fdopen(fd,'wb') as f:f.write((json.dumps(journal_committed,indent=2)+'\n').encode('utf8'))
  if journal_path.read_bytes()!=journal_raw:raise RuntimeError('Journal changed before commit marker')
  os.replace(tmp,journal_path)
  committed=True
 finally:
  if os.path.exists(tmp):os.unlink(tmp)
 if failure_before is not None:
  write_record(failure,success_record,failure_before)
 journal_path.unlink()
 print(json.dumps(audit,indent=2))
except Exception as ex:
 if committed:
  print('SYNC COMMITTED; cleanup incomplete, journal retained for coordinated review')
  raise
 # Roll back only bytes that are still exactly the candidates we wrote.
 rollback=[]; issues=[]
 for p,raw,_,candidate in reversed(candidates):
  if raw==candidate:continue
  current=p.read_bytes()
  if current==raw:continue
  if current!=candidate: issues.append('Concurrent chapter edit: '+p.name);continue
  fd,tmp=tempfile.mkstemp(prefix='.chapter-nav-restore-',suffix='.tmp',dir=p.parent)
  try:
   with os.fdopen(fd,'wb') as f:f.write(raw)
   if p.read_bytes()!=candidate:raise RuntimeError('Concurrent change before restore: '+p.name)
   os.replace(tmp,p);rollback.append(p.name)
  except Exception as restore_ex:issues.append(str(restore_ex))
  finally:
   if os.path.exists(tmp):os.unlink(tmp)
 # Restore prior manifest/audit only if still the exact versions this run wrote.
 for path,previous in ((n.MANIFEST,manifest_bytes),(n.AUDIT,audit_bytes)):
  current=path.read_bytes()
  if current==previous:continue
  expected=new_bytes if path==n.MANIFEST else audit_new_bytes
  if expected is None or current!=expected:issues.append('Unexpected metadata modification: '+path.name);continue
  fd,tmp=tempfile.mkstemp(prefix='.chapter-nav-meta-restore-',suffix='.tmp',dir=path.parent)
  try:
   with os.fdopen(fd,'wb') as f:f.write(previous)
   if path.read_bytes()!=expected:raise RuntimeError('Concurrent metadata change before restore: '+path.name)
   os.replace(tmp,path)
  except Exception as restore_ex:issues.append(str(restore_ex))
  finally:
   if os.path.exists(tmp):os.unlink(tmp)
 # Commit the failure record atomically before removing the journal.
 record=(json.dumps({'status':'PARTIAL SYNC: manual reconciliation required' if issues else 'SYNC FAILED: exact rollback completed','completed':done,'rolled_back':rollback,'recovery_issues':issues,'error':str(ex),'prior_record_sha256':n.digest(failure_before) if failure_before is not None else None},indent=2)+'\n').encode('utf8')
 write_record(failure,record,failure_before)
 if issues:
  # Bind the exact generated PARTIAL record before offering manual recovery.
  initial_journal=(json.dumps(journal,indent=2)+'\n').encode('utf8')
  journal_partial=dict(journal,partial_record_sha256=n.digest(record))
  fd,tmp=tempfile.mkstemp(prefix='.chapter-nav-journal-',suffix='.tmp',dir=journal_path.parent)
  try:
   with os.fdopen(fd,'wb') as f:f.write((json.dumps(journal_partial,indent=2)+'\n').encode('utf8'))
   if journal_path.read_bytes()!=initial_journal:raise RuntimeError('Journal changed before PARTIAL binding')
   os.replace(tmp,journal_path)
  finally:
   if os.path.exists(tmp):os.unlink(tmp)
 else:journal_path.unlink()
 raise
