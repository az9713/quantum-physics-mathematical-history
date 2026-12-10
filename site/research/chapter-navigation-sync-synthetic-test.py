"""Isolated synthetic end-to-end test; does not access any chapter content."""
import hashlib,json,shutil,subprocess,sys,tempfile
from pathlib import Path
here=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory(prefix='chapter-nav-test-') as t:
 book=Path(t)/'book'; research=book/'research'; chapters=book/'chapters';research.mkdir(parents=True);chapters.mkdir()
 for f in ['chapter_navigation.py','update-chapter-navigation.py','chapter-navigation-sync-plan.py','chapter-navigation-sync-apply.py','chapter-navigation-sync-recover.py']:
  shutil.copyfile(here/f,research/f)
 (book/'history.html').write_text('<title>History</title>')
 (book/'chapter-navigation.css').write_text('/* synthetic */')
 def index(extra=''):
  (book/'index.html').write_text(''.join(f'<a href="chapters/ch{i:02}.html">{i} - Synthetic {i}</a>' for i in range(1,73))+extra)
 index()
 for i in range(1,73):
  (chapters/f'ch{i:02}.html').write_bytes(f'<html><head><title>synthetic {i}</title></head><body><main><p>science {i}</p></main></body></html>'.encode())
 def run(script,*args):
  p=subprocess.run([sys.executable,str(research/script),*args],capture_output=True,text=True)
  if p.returncode: raise RuntimeError(p.stdout+p.stderr)
 run('update-chapter-navigation.py','plan');run('update-chapter-navigation.py','apply')
 supplement=chapters/'ch70-s02.html';original=b'<html><head><title>Synthetic supplement</title></head><body><main>science</main></body></html>'
 def block(k,content):return ('\n<!-- CHAPTER-NAV:'+k+':BEGIN -->\n'+content+'\n<!-- CHAPTER-NAV:'+k+':END -->\n').encode()
 blocks={'head':block('head','<link rel="stylesheet" href="../chapter-navigation.css">'),'top':block('top','<nav>Author top</nav>'),'bottom':block('bottom','<nav>Author bottom</nav>')}
 marked=original.replace(b'</head>',blocks['head']+b'</head>').replace(b'<main>',b'<main>'+blocks['top']).replace(b'</main>',blocks['bottom']+b'</main>');supplement.write_bytes(marked)
 external={'files':{'ch70-s02.html':{'raw_sha256':hashlib.sha256(marked).hexdigest(),'science_sha256':hashlib.sha256(original).hexdigest(),'blocks':{k:v.decode() for k,v in blocks.items()}}}}
 (research/'chapter-navigation-external-blocks.json').write_text(json.dumps(external),encoding='utf8')
 index('<a href="chapters/ch70-s02.html">Supplement</a>')
 run('chapter-navigation-sync-plan.py')
 proposal=json.loads((research/'chapter-navigation-sync-proposal.json').read_text())
 changed=[r['file'] for r in proposal['rows'] if not r['unchanged']]
 assert changed==['ch70.html','ch70-s02.html'],changed
 # Inject a failure after the first replacement in the temporary copy only.
 before={p.name:p.read_bytes() for p in chapters.glob('*.html')}
 old_manifest=(research/'chapter-navigation-manifest.json').read_bytes();old_audit=(research/'chapter-navigation-audit.json').read_bytes()
 apply=(research/'chapter-navigation-sync-apply.py').read_text(encoding='utf8')
 (research/'failure-injection.py').write_text(apply.replace('  done.append(p.name)',"  done.append(p.name); raise RuntimeError('synthetic failure')"),encoding='utf8')
 failed=subprocess.run([sys.executable,str(research/'failure-injection.py')],capture_output=True,text=True)
 assert failed.returncode and 'synthetic failure' in failed.stderr
 assert before=={p.name:p.read_bytes() for p in chapters.glob('*.html')}
 assert (research/'chapter-navigation-manifest.json').read_bytes()==old_manifest and (research/'chapter-navigation-audit.json').read_bytes()==old_audit
 assert not (research/'chapter-navigation-sync-journal.json').exists()
 # A failed rollback leaves an exact PARTIAL record bound into the journal;
 # manually invoked recovery must accept that exact record and restore pages.
 broken=apply.replace('  done.append(p.name)',"  done.append(p.name); raise RuntimeError('synthetic failure')")
 broken=broken.replace('   os.replace(tmp,p);rollback.append(p.name)',"   raise RuntimeError('synthetic rollback failure')")
 (research/'rollback-failure.py').write_text(broken,encoding='utf8')
 failed=subprocess.run([sys.executable,str(research/'rollback-failure.py')],capture_output=True,text=True)
 assert failed.returncode and 'synthetic failure' in failed.stderr
 journal=json.loads((research/'chapter-navigation-sync-journal.json').read_text())
 partial=(research/'chapter-navigation-sync-partial.json').read_bytes()
 assert journal['partial_record_sha256']==hashlib.sha256(partial).hexdigest()
 assert json.loads(partial)['status'].startswith('PARTIAL')
 run('chapter-navigation-sync-recover.py')
 assert before=={p.name:p.read_bytes() for p in chapters.glob('*.html')}
 assert not (research/'chapter-navigation-sync-journal.json').exists()
 # Inject failure after the process-level commit marker; recovery must finalize,
 # not roll back, the exact committed successor.
 (research/'commit-failure.py').write_text(apply.replace('  committed=True',"  committed=True; raise RuntimeError('synthetic cleanup failure')"),encoding='utf8')
 committed=subprocess.run([sys.executable,str(research/'commit-failure.py')],capture_output=True,text=True)
 assert committed.returncode and 'synthetic cleanup failure' in committed.stderr
 journal=json.loads((research/'chapter-navigation-sync-journal.json').read_text())
 assert journal['status']=='COMMITTED'
 # Alter each externally bound input; recovery must refuse without writing pages
 # or metadata. Restore the exact input before trying the next case.
 checkpoint={p.name:p.read_bytes() for p in chapters.glob('*.html')}
 metadata=[research/'chapter-navigation-manifest.json',research/'chapter-navigation-audit.json']
 metadata_before=[p.read_bytes() for p in metadata]
 for target in [book/'index.html',book/'chapter-navigation.css',research/'chapter-navigation-sync-proposal.json',research/'chapter-navigation-external-blocks.json',research/'chapter-navigation-sync-partial.json']:
  saved=target.read_bytes();target.write_bytes(saved+b' changed')
  denied=subprocess.run([sys.executable,str(research/'chapter-navigation-sync-recover.py')],capture_output=True,text=True)
  assert denied.returncode and checkpoint=={p.name:p.read_bytes() for p in chapters.glob('*.html')}
  assert metadata_before==[p.read_bytes() for p in metadata]
  target.write_bytes(saved)
 extra=chapters/'ch24-s01.html';extra.write_text('<html>extra</html>')
 denied=subprocess.run([sys.executable,str(research/'chapter-navigation-sync-recover.py')],capture_output=True,text=True)
 assert denied.returncode;extra.unlink()
 run('chapter-navigation-sync-recover.py')
 audit=json.loads((research/'chapter-navigation-audit.json').read_text())
 assert audit['changed_files']==changed and audit['count']==73
 assert not (research/'chapter-navigation-sync-journal.json').exists()
 assert original in [p.read_bytes() for p in (research/'chapter-navigation-snapshots').glob('*.bin')]
 print('PASS: isolated synthetic initial apply and coordinated sync; clean and failed rollback recovery, external-conflict refusal, and postcommit finalization pass; only parent/new supplement changed; originals archived')
