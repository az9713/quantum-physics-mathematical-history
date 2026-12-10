"""Independent C15 reconstruction. Atomic units a=1. No author modules or inputs from author calculation ledgers."""
from fractions import Fraction as F
from math import factorial as fac, exp
from pathlib import Path
from collections import defaultdict
import json,re,sys,hashlib,xml.etree.ElementTree as ET
B=Path(__file__).resolve().parents[1]
doc=(B/'chapters/ch15.html').read_bytes()
out=dict(hash=hashlib.sha256(doc).hexdigest(),python=sys.version)
# Laguerre coefficient polynomials via degree recurrence, low degree first.
def L(p,s,k):
    prev=[]; cur=[F(1)]
    for d in range(p):
        new=[F(0)]*(d+2)
        for j,c in enumerate(cur):
            new[j]+=(2*d+s+1)*c
            new[j+1]-=k*c
        for j,c in enumerate(prev): new[j]-=(d+s)*c
        prev,cur=cur,[c/(d+1) for c in new]
    return cur
def moment(P,Q,b,v):
    return sum(c*d*fac(i+j+v)/b**(i+j+v+1) for i,c in enumerate(P) for j,d in enumerate(Q))
def states(n):
    for m in range(1-n,n):
        for i in range(n-abs(m)):yield i,n-abs(m)-1-i,m
def triple(t):return 100*t[0]+10*t[1]+abs(t[2])+1
def weight(n,t):
    i,j,m=t;s=abs(m)
    return F(fac(i)*fac(j),n**(4+2*s)*fac(i+s)*fac(j+s))
def strength(n,A,r,B):
    s,t=abs(A[2]),abs(B[2])
    cross=A[2]!=B[2]
    v=(s+t+cross)//2
    def M(index,h):return moment(L(A[index],s,F(1,n)),L(B[index],t,F(1,r)),F(n+r,2*n*r),v+h)
    k=1 if cross else 2
    return weight(n,A)*weight(r,B)*(M(0,k)*M(1,0)+(1 if cross else -1)*M(0,0)*M(1,k))**2/(8 if cross else 16)
# Aggregate over signed m and shifts, quotient by simultaneous azimuth/direction reversal.
rows={};sticks=defaultdict(F);series={}
for n in range(2,10):
    for r in range(1,min(3,n)):
        sums=defaultdict(F);tab=defaultdict(F)
        for A in states(n):
            for C in states(r):
                q=C[2]-A[2]
                if abs(q)>1:continue
                delta=n*(A[0]-A[1])-r*(C[0]-C[1])
                S=strength(n,A,r,C)
                sums[q]+=S
                if (n,r)==(3,2):sticks[abs(q),delta]+=S
                if r==2 and n<=6 and (delta>0 or (delta==0 and A[0]>=A[1])):
                    tab[triple(A),triple(C),delta]+=S/(1+abs(q))
        assert sums[-1]==sums[0]==sums[1]
        J=8*F(n*n-r*r,2*n*n*r*r)**4*sum(sums.values())
        exact=F(128*(n-1)**(2*n-1),n*(n+1)**(2*n+1)) if r==1 else F(64*(n-2)**(2*n-3)*(3*n*n-4)*(5*n*n-4),n*(n+2)**(2*n+3))
        assert J==exact
        series[f'{n}->{r}']=str(J)
        if tab:
            scale=sums[0]/(2*{3:4715,4:836,5:300685,6:572}[n])
            if n==3:unit=scale
            for key,val in tab.items():
                assert val%scale==0
                rows[key]=int(val/scale)
assert len(rows)==56
found=re.findall(r'(\d{3})→(\d{3}), (\d+):(\d+)',doc.decode().replace('<strong>',''))
assert len(found)==56
for a,b,d,v in found:
    key=int(a),int(b),int(d)
    assert rows[key]==(83232 if key==(302,101,13) else int(v))
assert F(series['5->2'])/3==F(64*3**6*121*71,5*7**13)
out.update(series_J=series,rows={str(k):v for k,v in rows.items()},unit=str(unit),p476=float(F(series['5->2'])/3))
def svg(name):return ET.parse(B/f'figures/ch15-{name}.svg')
def coords(p):return list(map(float,re.findall(r'[\d.]+',p.attrib['d'])))
g=svg('stark')
for q,rect in enumerate(g.findall('.//{*}clipPath/{*}rect')):
    x,y,w,h=(float(rect.attrib[k]) for k in ('x','y','width','height'))
    seen=[]
    for p in g.findall(f'.//*[@id="LineCollection_{q+1}"]/{{*}}path'):
        u,v,u2,v2=coords(p)
        d=(u-x)*18/w-9
        assert abs(d-round(d))<1e-6 and u==u2 and abs(y+h-v)<2e-6
        assert abs((v-v2)*12000/h-float(sticks[q,round(d)]/unit))<.001
        seen.append(round(d))
    assert sorted(seen)==sorted(d for (j,d),v in sticks.items() if j==q and v)
out['sticks']={str(k):str(v/unit) for k,v in sticks.items() if v}
g=svg('radial')
paths=[p for p in g.findall('.//{*}path') if 'clip-path' in p.attrib and 'stroke-width: 2;' in p.attrib.get('style','')]
assert len(paths)==3
functions=[lambda x:4*x*x*exp(-2*x),lambda x:x*x*(2-x)**2*exp(-x)/8,lambda x:x**4*exp(-x)/24]
checks=[]
for p,fn in zip(paths,functions):
    xy=coords(p)
    points=list(zip(xy[::2],xy[1::2]))
    x0,y0=points[0];xmax=points[-1][0]
    assert abs(xmax-x0-586.556395)<1e-5
    err=max(abs(y0-y-(y0-53.076856)*2*fn(20*(x-x0)/(xmax-x0))) for x,y in points)
    assert err<.25,err
    checks.append([len(points),err])
out['radial_vertices_and_max_vertical_error_pt']=checks
def tail(k,b):return exp(-20*b)*sum(fac(k)*20**j/fac(j)/b**(k+1-j) for j in range(k+1))
out['tail20']=[4*tail(2,2),(4*tail(2,1)-4*tail(3,1)+tail(4,1))/8,tail(4,1)/24]
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2))
print(out)

