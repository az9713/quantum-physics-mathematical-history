from pathlib import Path
import hashlib,json
B=Path(__file__).resolve().parents[1]
p=B/'lives/fermi.html';h=hashlib.sha256(p.read_bytes()).hexdigest()
assert h=='36ea52ea1efa4b460ef249ee7574cdc313980f5d59f82ad2d329f7d3f9b58b43'
assert h in (B/'reviews/life-fermi-history.md').read_text(encoding='utf-8')
p=B/'research/root-sync-production.py';s=p.read_text(encoding='utf-8')
for a,b in [('nine reviewed life portraits','ten reviewed life portraits'),('Fermi’s life portrait','Dirac’s life portrait'),("'reviewed_full_lives':9","'reviewed_full_lives':10"),("('born','Max Born')]","('born','Max Born'),('fermi','Enrico Fermi')]")]:
 assert a in s or b in s,a
 s=s.replace(a,b)
p.write_text(s,encoding='utf-8')
p=B/'research/build_bibliography.py';s=p.read_text(encoding='utf-8')
s=s.replace("'heisenberg','pauli','born']","'heisenberg','pauli','born','fermi']")
p.write_text(s,encoding='utf-8')
(B/'production/reviewed-lives-fermi-checkpoint.json').write_text(json.dumps({'life':'Enrico Fermi','html_sha256':h,'history':'reviews/life-fermi-history.md','status':'bounded independent historical PASS; science corpus and whole book remain open'},indent=2)+'\n',encoding='utf-8')
print('Integrated exact Fermi life review; ten reviewed life portraits.')
