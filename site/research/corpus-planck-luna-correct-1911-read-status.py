from pathlib import Path
import csv, hashlib, json, os, tempfile, io
base=Path('book/research')
log=base/'corpus-planck-luna-source-log.json'
mat=base/'corpus-planck-luna-matrix.csv'
packet=base/'corpus-planck-luna-source-packet.md'
audit=base/'corpus-planck-luna-audit.md'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def atomic_bytes(path, content):
    fd,tmp=tempfile.mkstemp(prefix=path.name+'.',suffix='.tmp',dir=path.parent)
    try:
        with os.fdopen(fd,'wb') as f:f.write(content)
        os.replace(tmp,path)
    finally:
        if os.path.exists(tmp):os.unlink(tmp)
    assert path.read_bytes()==content
before_log=sha(log); before_mat=sha(mat)
data=json.loads(log.read_text(encoding='utf-8'))
source=[x for x in data['sources'] if x.get('id')=='BBAW-1911-JULY-ORIGINAL']
assert len(source)==1
row=source[0]
row['inspection']=('Visually inspected all nine original article page images, printed pp.723-731 (local PDF pp.19-27). Equations (1)-(32) and the model narrative were checked against the page images. pp.724-728 establish continuous absorption at constant rate, random threshold emissions that remove the oscillator’s entire current energy, the stationary within-band density recurrence, the geometric band probabilities, and mean energy with ε/2 from the continuous within-band coordinate. pp.729-730 independently verify the Boltzmann entropy maximization and temperature/emission formulas. p.731 explicitly says free-radiation coupling requires a separate physical hypothesis. The source does not posit discrete oscillator energy eigenlevels or a modern field-vacuum zero-point energy.')
row['read_limits']=('All nine article page images were visually inspected; equations (1)-(32) and relevant prose checked. This is not a diplomatic transcription or independent review acceptance. February DPG communication is a distinct version and has only its opening pages inspected. Free-radiation relation remains Planck’s explicitly additional hypothesis.')
row['interpretive_limit']=('The ε/2 mean comes from averaging the continuous p coordinate in U=nε+p over a band of width ε; it is not a discrete zero-point eigenlevel. The model quantizes emission events, retains continuous absorption, and is not claimed by Planck to capture actual radiation in all essential features.')
logbytes=(json.dumps(data,ensure_ascii=False,indent=2)+'\n').encode('utf-8')
json.loads(logbytes.decode('utf-8'))
atomic_bytes(log,logbytes)
rows=list(csv.DictReader(mat.open(encoding='utf-8-sig',newline='')))
assert len(rows)==96 and len({r['record_id'] for r in rows})==96
m=[r for r in rows if r['record_id']=='P-1911-14'];assert len(m)==1
m[0]['source_status']=('All nine original article page images, printed pp.723-731, visually inspected; equations (1)-(32) checked; continuous-absorption/threshold-emission model and geometric band law independently reconstructed in C01-S01. Independent review pending; distinct February version only partly read.')
m[0]['required_original_source_work']=('Compare the full July source against the distinct February DPG proposal; maintain Planck’s continuous within-band energy and threshold emission model, derive the band recurrence and ε/2 as a within-band mean, then independently re-review. Do not call ε/2 a discrete zero-point eigenlevel or derive free radiation without Planck’s extra hypothesis.')
sio=io.StringIO(newline='');w=csv.DictWriter(sio,fieldnames=list(rows[0].keys()),lineterminator='\n');w.writeheader();w.writerows(rows)
atomic_bytes(mat,sio.getvalue().encode('utf-8-sig'))
assert len(list(csv.DictReader(mat.open(encoding='utf-8-sig',newline=''))))==96
text=packet.read_text(encoding='utf-8')
old='Full article pp.723–731. This pass visually inspected printed pp.723–724 and 729–731 (local PDF pages 19–20, 25–27); pp.725–728 remain uninspected. Page 729 contains the entropy maximization setup; p.730 equations (26)–(32) produce the ε/2 term in mean oscillator energy; p.731 says the free-space radiation relation requires an additional physical hypothesis. Full derivation audit remains open.'
new='All nine article page images, printed pp.723–731 (local PDF pp.19–27), are now visually inspected; equations (1)–(32) and relevant narrative were checked. Pages 724–728 show continuous absorption, random threshold emissions that reset the oscillator after its whole current energy is emitted, and the geometric band-density recurrence. The mean ε/2 comes from the continuous within-band coordinate, not from a discrete zero-point eigenlevel. Page 729 sets up the Boltzmann entropy maximum, p.730 derives the temperature/emission formulas, and p.731 explicitly adds a separate free-radiation hypothesis. The modern expanded derivation is in chapters/ch01-s01.html; independent review remains pending.'
assert old in text
atomic_bytes(packet,text.replace(old,new).encode('utf-8'))
audittext=audit.read_text(encoding='utf-8')
audittext+='''

## Primary-source inspection update — July 1911 article

On 2026-12-09 the four previously unread local page images for printed pp.725–728 were rendered from the locally held original Academy-volume scan and visually inspected. Together with the already inspected pages 723–724 and 729–731, all nine page images and equations (1)–(32) have now been checked. The source states that absorption raises oscillator energy continuously, while emission may occur randomly at energy thresholds and removes the oscillator’s entire current energy. Its geometric probability is a band-occupation law for the intervals [nε,(n+1)ε), with continuous within-band coordinate p. Thus the mean ε/2 is E[p] for a uniform band coordinate, not a discrete oscillator zero-point eigenlevel. Planck says on p.731 that free-radiation coupling needs a new physical hypothesis. The updated original-source status is recorded in the JSON source log; the pre-correction log is preserved at SHA-256 A7000EE7FFFFA3EB5C86421AD52F3C15F04DC553B40C069BF34D6A8479179D42. Independent chapter review remains pending.
'''
atomic_bytes(audit,audittext.encode('utf-8'))
print(json.dumps({'before_log':before_log,'after_log':sha(log),'before_matrix':before_mat,'after_matrix':sha(mat),'packet':sha(packet),'audit':sha(audit)},indent=2))
