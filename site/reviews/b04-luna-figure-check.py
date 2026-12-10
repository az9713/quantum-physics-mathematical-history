import csv, hashlib, json, math
from pathlib import Path
root=Path(__file__).resolve().parents[1]
fig=root/'figures'
rows=list(csv.DictReader((fig/'b04-packet.csv').open(encoding='utf-8',newline='')))
assert len(rows)==3003
expected_taus=[0.0,1.0,3.0]
for j,tau in enumerate(expected_taus):
    part=rows[j*1001:(j+1)*1001]
    assert len(part)==1001 and all(float(r['tau'])==tau for r in part)
    xs=[float(r['X']) for r in part]
    assert xs[0]==-10.0 and xs[-1]==10.0
    assert all(abs((b-a)-0.02)<1e-12 for a,b in zip(xs,xs[1:]))
    for r in part:
        x=float(r['X']); v=float(r['dimensionless_density']); v_exact=math.exp(-x*x/(1+tau*tau))/math.sqrt(math.pi*(1+tau*tau))
        assert abs(v-v_exact)<2e-15*max(1,v_exact),(x,tau,v,v_exact)
        assert abs(float(r['exact_dimensionless_variance'])-(1+tau*tau)/2)<1e-14
m=json.loads((fig/'b04-packet-manifest.json').read_text())
for name,digest in m['hashes'].items():
    assert hashlib.sha256((fig/name).read_bytes()).hexdigest()==digest
print(json.dumps({'result':'PASS','rows':len(rows),'tau_values':expected_taus,'points_each':1001,'analytic_formula':'matched rowwise','manifest_hashes':'match','normalization':'analytic claim only; no finite-window numeric integral used'},indent=2))
