"""Synthetic exact-template and line-ending regression checks; no chapter writes."""
import chapter_navigation as n
row=n.load_manifest()['rows'][0]
bs={k:v.encode('utf8') for k,v in row['blocks'].items()}
base=b'<head></head>\r\n<main>scientific bytes\r\n</main>'
for mode in ('LF','CRLF','mixed'):
    altered={k:(v.replace(b'\n',b'\r\n') if mode=='CRLF' or (mode=='mixed' and k=='top') else v) for k,v in bs.items()}
    payload=n.inject(base,altered)
    stripped,variants=n.strip_known(payload,row)
    assert stripped==base
    assert variants['top']==('LF' if mode=='LF' else 'CRLF')
    assert variants['head']==('CRLF' if mode=='CRLF' else 'LF')
    for bad in (payload.replace(b'Chapter navigation, beginning',b'Chapter navigation, altered',1),payload+altered['head'],payload.replace(altered['bottom'],b'',1)):
        try: n.strip_known(bad,row)
        except ValueError: pass
        else: raise AssertionError('Altered, duplicate or missing template accepted')
print('PASS: LF, CRLF, mixed blocks; exact scientific recovery; altered/duplicate/missing blocks rejected')
