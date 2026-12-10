import csv, hashlib, json, math
from pathlib import Path
root=Path(__file__).resolve().parents[1]
fig=root/'figures'
# Check logarithmic factorial lemma for a finite sweep including n=0.
for n in range(10001):
    if n==0: continue
    v=math.lgamma(n+1)
    lower=n*math.log(n)-n+1
    upper=lower+math.log(n)
    assert lower-1e-12 <= v <= upper+1e-12, (n,v,lower,upper)
# Check B02.5 error envelope.
for n in range(10001):
    e=(math.lgamma(n+1)-(n*math.log(n)-n)) if n else 0.0
    assert abs(e)<=1+math.log(n+1)+1e-12
# Check exact figure table claims and bound for each row.
rows=list(csv.DictReader((fig/'b02-counting.csv').open(encoding='utf-8',newline='')))
assert len(rows)==263
for r in rows:
    N,n=int(r['N']),int(r['n']); p=float(r['p']); c=int(r['multiplicity'])
    assert c==math.comb(N,n)
    h=-(p*math.log(p) if p else 0)-((1-p)*math.log1p(-p) if p<1 else 0)
    val=math.log(c)/N
    bound=3*(1+math.log(N+1))/N
    assert abs(val-h)<=bound+2e-13
    assert abs(abs(val-h)-float(r['absolute_gap']))<2e-13
    assert abs(bound-float(r['proved_uniform_error_bound']))<2e-13
    assert val<=h+2e-13
# Exhaustively check finite B/F entropy approximations against displayed bounds.
for n in range(101):
  for g in range(1,101):
    sb=(math.lgamma(n+g)-math.lgamma(n+1)-math.lgamma(g+1)) + math.log(g/(n+g))
    # exact log C(n+g-1,n) via lgamma; entropy target cancels L.
    t=((n+g)*math.log(n+g) if n+g else 0)-(n*math.log(n) if n else 0)-g*math.log(g)
    assert abs(sb-t)<=3+4*math.log(n+g+1)+1e-12
    for k in range(min(g,n)+1):
      exact=math.lgamma(g+1)-math.lgamma(k+1)-math.lgamma(g-k+1)
      target=(g*math.log(g) if g else 0)-(k*math.log(k) if k else 0)-((g-k)*math.log(g-k) if g-k else 0)
      assert abs(exact-target)<=3*(1+math.log(g+1))+1e-12
# Check the dilute bounds over sampled domains, including endpoints.
for a0 in [0.1,0.5,0.9,0.999]:
  for j in range(1001):
    a=a0*j/1000
    b=(1+a)*math.log1p(a)-a
    assert -1e-14<=b<=a*a/2+1e-13
    if a<1:
      f=-(1-a)*math.log1p(-a)-a if a else 0.0
      assert -a*a/(2*(1-a0))-1e-12<=f<=1e-13
m=json.loads((fig/'b02-counting-manifest.json').read_text())
for name,digest in m['hashes'].items():
    assert hashlib.sha256((fig/name).read_bytes()).hexdigest()==digest
print(json.dumps({'result':'PASS','factorial_sweep':10000,'figure_rows':len(rows),'boson_grid':'n=0..100,g=1..100','fermion_grid':'g=1..100; all valid n','dilute_a0':[.1,.5,.9,.999],'manifest_hashes':'match'},indent=2))
