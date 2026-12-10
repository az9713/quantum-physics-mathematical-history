"""Record the scoped independent-history repair without changing proved mathematics."""
from pathlib import Path
import json,hashlib
B=Path(__file__).resolve().parents[1]
p=B/'research/ch20-ledger.json'; x=json.loads(p.read_text(encoding='utf8'))
h=hashlib.sha256((B/'chapters/ch20.html').read_bytes()).hexdigest()
x['frozen_sha256']=h
x['status']='Independent-history requested source-trail repair applied; previous bounded mathematics pass retained for unchanged mathematics; history recheck and presentation refresh pending.'
for s in x['source_inspection']:
 if s['id']=='G': s['actually_viewed']='Original117–121,133; bound volume contentsIII issue1–2 closure29November1926; exact delivery unknown'
 if s['id']=='A32': s['actually_viewed']='Original238–239 in C21 retained images; signature1September versus issue9September1932; adjacent articles excluded'
x['source_inspection'] += [
 {'id':'G28','file':'sources/primary/ch20_gordon1928-original.pdf','actually_viewed':'all11–14; boundvolumecontentsIII closure5April1928','scope':'selected exact radial-spectrum argument locations; no priority or full convention equivalence claim'},
 {'id':'Da28','file':'reviews/history-review-20-darwin.pdf','actually_viewed':'654,672–673,680 only','scope':'selected original attribution, recurrence termination, eq8.8–8.9 and summary; other23pages not technically collated'}]
x['history_repair']={'prior_hash':'ee43e13ace400e0b86852048d0f988e357691281bd1add6265cb4861094707e2','new_hash':h,'findings':'H20.02/H20.04/H20.10','change':'Add Gordon1928 and Darwin1928 selected exact-spectrum trail; Gordon121 current and Dirac611 explicit credit; issueclosure versus delivery; A32 original date separation. No equation or proof changes.'}
p.write_text(json.dumps(x,indent=2,ensure_ascii=False),encoding='utf8')
p=B/'research/ch20-review-handoff.md'; s=p.read_text(encoding='utf8'); s=s.replace('Current repaired freeze SHA256: `ee43e13ace400e0b86852048d0f988e357691281bd1add6265cb4861094707e2`.','Current history-repaired freeze SHA256: `'+h+'`.\n\nThe previous bounded mathematical recheck applies to ee43e13a. The present change adds only documentary attribution and source access/date records. History recheck and presentation refresh are pending; no new mathematical formula or proof was changed.')
s+='\n## Scoped history repair\n\nH20.02, H20.04 and H20.10 applied: Gordon1928 original11–14 and contentsIII, Darwin1928 selected654/672–673/680 actually inspected; selected contemporary exact-spectrum attribution added without priority inference. Gordon1926 original121 current, Dirac611 credit and volume40 contentsIII closure inspected. A32 original238–239 inspected, signature1Sept versus9Sept issue. Source images retained ch20-history-*. New file ch20_gordon1928-original.pdf is an exact4page extract of the shared read-only master. No derivation changed.\n'
p.write_text(s,encoding='utf8')
print(h)
