"""Plan or apply static navigation only after an explicit coordinated apply.

  python book/research/update-chapter-navigation.py plan
  python book/research/update-chapter-navigation.py apply
  python book/research/update-chapter-navigation.py inspect ch01.html

Plan reads all canonical chapter bytes and writes only chapter-navigation evidence.
Apply refuses any mismatch with the planned inputs, saves content-addressed .bin
snapshots, and changes no shared stylesheet or index. Never renders any chapter.
"""
import argparse, json, os, tempfile
from pathlib import Path
import chapter_navigation as n

p=argparse.ArgumentParser(); p.add_argument('command',choices=['plan','apply','inspect']); p.add_argument('file',nargs='?'); args=p.parse_args()
def writejson(path,obj): Path(path).write_text(json.dumps(obj,indent=2,ensure_ascii=False)+'\n',encoding='utf8')
if args.command=='plan':
    manifest=n.make_manifest(); writejson(n.MANIFEST,manifest)
    audit={'status':'DRY RUN ONLY: no chapter HTML modified','count':manifest['count'],'main_count':manifest['main_count'],
      'supplement_count':manifest['supplement_count'],'all_navigation_stripping_recovers_original':True,
      'history_target_exists':manifest['history_target_exists'],'index_sha256':manifest['index_sha256'],'css_sha256':manifest['css_sha256'],
      'restricted_chapters':'C43, C44, C46, C55 and C60: byte/static reference checks only; no rendering',
      'previews':[{k:r[k] for k in ('file','pre_sha256','post_sha256','science_sha256')} for r in manifest['rows']]}
    writejson(n.AUDIT,audit);print(json.dumps({k:v for k,v in audit.items() if k!='previews'},indent=2))
elif args.command=='inspect':
    if not args.file: p.error('inspect requires canonical filename')
    name=Path(args.file).name
    if name!=args.file or not n.FILE_RE.fullmatch(name): p.error('supply only a canonical chapter filename')
    print(json.dumps(n.inspect(n.CHAPTERS/name,n.load_manifest()),indent=2))
else:
    manifest=n.load_manifest()
    if not (n.ROOT/'history.html').is_file():raise SystemExit('History hub is not present; apply refused')
    if n.digest(n.CSS.read_bytes())!=manifest['css_sha256'] or n.digest((n.ROOT/'index.html').read_bytes())!=manifest['index_sha256']:raise SystemExit('Index or navigation CSS changed after plan; replan required')
    live=n.canonical(); planned={r['file'] for r in manifest['rows']}
    if {x.name for x in live.values()}!=planned:raise SystemExit('Canonical file set changed after plan; replan required')
    # Preflight all files before any write; catches active author changes.
    for row in manifest['rows']:
        if n.digest((n.CHAPTERS/row['file']).read_bytes())!=row['pre_sha256']:raise SystemExit('Chapter changed since plan: '+row['file']+'; no chapters changed by this run')
    n.BACKUPS.mkdir(parents=True,exist_ok=True);done=[]
    try:
        for row in manifest['rows']:
            target=n.CHAPTERS/row['file']; original=target.read_bytes()
            if n.digest(original)!=row['pre_sha256']:raise RuntimeError('Concurrent change before write: '+row['file'])
            snapshot=n.BACKUPS/(row['pre_sha256']+'.bin')
            if snapshot.exists():
                if snapshot.read_bytes()!=original:raise RuntimeError('Snapshot hash collision or corruption: '+row['file'])
            else:
                with snapshot.open('xb') as f:f.write(original)
            bs={k:v.encode('utf8') for k,v in row['blocks'].items()};candidate=n.inject(original,bs)
            recovered,actual=n.strip(candidate)
            if recovered!=original or actual!=bs or n.digest(candidate)!=row['post_sha256']:raise RuntimeError('Candidate verification failed: '+row['file'])
            # The external coordinator must keep all writers idle for this short window.
            fd,tmp=tempfile.mkstemp(prefix='.chapter-nav-',suffix='.tmp',dir=target.parent)
            try:
                with os.fdopen(fd,'wb') as f:f.write(candidate)
                if n.digest(target.read_bytes())!=row['pre_sha256']:raise RuntimeError('Concurrent change before replace: '+row['file'])
                os.replace(tmp,target)
            finally:
                if os.path.exists(tmp):os.unlink(tmp)
            check=n.inspect(target,manifest)
            if not (check['expected_template'] and check['matches_original_science'] and check['matches_injected_candidate']):raise RuntimeError('Post-write verification failed: '+row['file'])
            done.append(check)
    except Exception as ex:
        writejson(n.AUDIT,{'status':'PARTIAL APPLY: do not infer full completion','error':str(ex),'completed':done});raise
    writejson(n.AUDIT,{'status':'APPLIED AND BYTE-VERIFIED','completed':done,'count':len(done),'css_sha256':manifest['css_sha256']})
    print(json.dumps({'status':'APPLIED AND BYTE-VERIFIED','count':len(done)},indent=2))
