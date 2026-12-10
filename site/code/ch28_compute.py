"""Reproduce C28 checks and plots from the book tree. No browser required."""
from pathlib import Path
from itertools import combinations,permutations
import math,json,hashlib
import numpy as np
import sympy as sp
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from scipy.special import comb
from scipy.linalg import expm
from ch28_hydrogen import evaluate
root=Path(__file__).resolve().parents[1]
results={'tolerance':2e-11}
def test(name,a,b):
    e=float(np.max(np.abs(np.array(a)-np.array(b))))
    results[name]=max(results.get(name,0),e)
    assert e<results['tolerance'], (name,e)
for t in [-2.,-.35,0,.1,1.25]:
    U=3.
    pairs=list(combinations(range(4),2))
    H=np.zeros((6,6))
    for i,pair in enumerate(pairs):
        H[i,i]=U*(pair[0]//2==pair[1]//2)
        for k,l in enumerate(pair):
            new=l^2
            if new in pair: continue
            ordered=list(pair);ordered[k]=new
            j=pairs.index(tuple(sorted(ordered)))
            H[j,i]=-t*(1 if ordered==sorted(ordered) else -1)
    J=(np.hypot(U,4*t)-U)/2
    evals,vecs=np.linalg.eigh(H)
    test("dimer spectrum",evals,[-J,0,0,0,U,U+J])
    singlet=np.array([0,0,1,-1,0,0])/np.sqrt(2)
    double=np.array([1,0,0,0,0,1])/np.sqrt(2)
    d=2*t/(U+J); psi=(singlet+d*double)/np.hypot(1,d)
    test("dressed eigenvector",H@psi,-J*psi)
    test("charge weight",sum(psi[[0,5]]**2),J/(U+2*J))
    assert -1e-14<=4*t*t/U-J<=16*t**4/U**3+1e-14
    test("time evolution",expm(-1j*H*1.31)@psi,psi*np.exp(1j*1.31*J))
words=list(permutations(range(3)))
for a,b,c in [(2,-3,5),(1,1,1),(-1,0,1)]:
    M=np.zeros((6,6))
    for i,w in enumerate(words):
        for x,y,k in [(0,1,a),(1,2,b),(0,2,c)]:
            row=tuple(y if l==x else x if l==y else l for l in w)
            M[words.index(row),i]+=k
    R=np.sqrt(a*a+b*b+c*c-a*b-b*c-a*c)
    test("six assignment roots",np.linalg.eigvalsh(M),sorted([a+b+c,-a-b-c,R,R,-R,-R]))
rng=np.random.default_rng(28)
for _ in range(20):
    V=rng.standard_normal((7,7))+1j*rng.standard_normal((7,7))
    V=V+V.conj().T;V*=.1/np.linalg.norm(V,2)
    e=np.linalg.eigvalsh(np.diag([-2,-1,0,0,1,3,6])+V)[2:4]
    assert np.max(np.min(abs(e[:,None]-np.linalg.eigvalsh(V[2:4,2:4])),axis=1))<=.01/.8
results['secular clusters tested']=20
def swaps(N,edges):
    A=np.zeros((2**N,2**N))
    for w in range(2**N):
        for i,j in edges:
            m=((w>>i)^(w>>j))&1
            A[w^(m<<i)^(m<<j),w]+=1
    return A
for N in [3,4,5,6,8]:
    cycle=[(i,(i+1)%N) for i in range(N)]
    A=swaps(N,cycle)
    test('ring ground multiplicity',sum(abs(np.linalg.eigvalsh(A)-N)<1e-9),N+1)
    if N==3:test('triangle AF',np.linalg.eigvalsh(A/2-.75*np.eye(8)),[-.75]*4+[.75]*4)
    if N%2:continue
    for edges in [cycle,list(combinations(range(N),2)),cycle+[(i,i+N//2) for i in range(N//2)]]:
        A=swaps(N,edges); n=N//2; L=len(edges); z=L//n
        tr=np.diag(A); tr2=np.sum(A**2,axis=1)
        for s in range(n+1):
            weights=np.array([int(i.bit_count()==n-s)-int(i.bit_count()==n-s-1) for i in range(2**N)])
            f=sum(weights); r=(s*s+s+n*n-2*n)/(n*(2*n-1))
            c=(3*r-1)/2-r*r; v=1-r*r; d=-(v+2*(N-2)*c)/math.comb(N-2,2)
            test('sector mean',weights@tr/f,L*r)
            test('sector variance',weights@tr2/f-(weights@tr/f)**2,L*(v+2*(z-1)*c+(L-2*z+1)*d))
n,s=sp.symbols('n s')
r=(s*s+s+n*n-2*n)/(n*(2*n-1))
c=(3*r-1)/2-r*r; v=1-r*r; d=-(v+2*(2*n-2)*c)*2/((2*n-2)*(2*n-3))
for j,ratio,original in [(2,r,2*(2*s+1)*(s*s+s+n*n-2*n)),
(3,c+r*r,2*(n-1)*(6*s**3+9*s*s+s*(2*n*n-10*n+3)+n*(n-5))),
(4,d+r*r,4*(2*s**5+5*s**4+4*s**3*(n*n-5*n+4)+s*s*(6*n*n-30*n+19)+2*s*(n**4-6*n**3+15*n*n-14*n+3)+n**4-6*n**3+14*n*n-9*n))]:
    assert sp.cancel((2*s+1)*sp.prod(2*n-k for k in range(j))*ratio-original)==0
results['HF13 polynomial identities']=3
assert 1-sp.Rational(1,6)+sp.Rational(1,30)+sp.Rational(81,2240)>sp.Rational(7,8)
for n in (3,7,13):
    for alpha in (0.,.12,-.25):
        b=2.;z=8
        def g(j):return np.exp(b*j*j/(2*n)-b*b*j*j*(4*n*n-j*j)/(8*z*n**3))
        def C(j):return math.comb(2*n,n+j)
        def A(j):return sum(np.exp(alpha*m) for m in range(-j,j+1))
        S=sum((C(j)-C(j+1))*g(j)*A(j) for j in range(n+1))
        S1=sum(C(m)*np.exp(alpha*m)*g(m) for m in range(-n,n+1))
        S2=sum(C(j+1)*A(j)*(g(j+1)-g(j)) for j in range(n))
        test('Abel relative',(S1+S2)/S,1.)
q=np.arange(-8,8)*np.pi/8
a=np.eye(16);L=a-(np.roll(a,1,axis=0)+np.roll(a,-1,axis=0))/2
for x in q:
    v=np.exp(1j*x*np.arange(16))/4
    test('ring Fourier modes',L@v,(1-np.cos(x))*v)
results['helium half splitting Ry']=14/(3*2.5**7)
results['hydrogen']=evaluate()
mpl.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'c28','font.size':12,'axes.spines.top':False,'axes.spines.right':False,'path.simplify':False})
for label in ['dimer','magnon']:
    fig,ax=plt.subplots(figsize=(9,4.9));fig.subplots_adjust(left=.115,bottom=.16,right=.96,top=.93)
    ax.grid(alpha=.22);ax.set_axisbelow(True)
    if label=='dimer':
        x=np.linspace(0,.5,401);y=np.hypot(1,4*x)
        ax.plot(x,(y-1)/2,c='#164e83',lw=2.8,label='Exact splitting / U',gid='exact')
        ax.plot(x,4*x*x,':',c='#a2371c',lw=2.8,label='Leading splitting / U',gid='quadratic')
        ax.plot(x,(1-1/y)/2,'--',c='#127361',lw=2.5,label='Double occupancy probability',gid='charge')
        ax.set(xlim=(0,.5),ylim=(0,1.04),xlabel='Hopping magnitude  |t| / U',ylabel='Dimensionless value')
    else:
        x=np.linspace(-np.pi,np.pi,513)
        ax.plot(x,1-np.cos(x),c='#164e83',lw=2.8,label='Cosine dispersion',gid='exact')
        ax.plot(x,x*x/2,'--',c='#a2371c',lw=2.3,label='Long-wave estimate',gid='quadratic')
        ax.plot(q,1-np.cos(q),'o',c='#164e83',mec='white',ms=7,label='16 allowed momenta',gid='ring')
        ax.set(xlim=(-3.3,3.3),ylim=(-.1,5.1),xlabel='Wave number × spacing  ka',ylabel='Excitation energy / F')
        ax.set_xticks(np.arange(-2,3)*np.pi/2,['−π','−π/2','0','π/2','π'])
    ax.legend(loc='upper left' if label=='dimer' else 'upper center',frameon=False)
    p=root/f'figures/ch28-{label}.svg'
    fig.savefig(p,metadata={'Date':None})
    fig.savefig(root/f'research/ch28-{label}.png',dpi=100)
    import xml.etree.ElementTree as et,re
    tree=et.parse(p);pointscale=72/fig.dpi
    for line in ax.lines:
        group=tree.find(".//*[@id='"+line.get_gid()+"']")
        if line.get_gid()=='ring':
            points=np.array([(float(e.get('x')),float(e.get('y'))) for e in group.findall('.//{*}use')])
        else:
            points=np.array(re.findall(r'[ML]\s+([.\d-]+)\s+([.\d-]+)',group.find('.//{*}path').get('d')),float)
        assert len(points)==len(line.get_xdata())
        points[:,1]=fig.get_figheight()*72-points[:,1]
        data=ax.transData.inverted().transform(points/pointscale)
        error=np.max(abs(data-line.get_xydata()));assert error<1e-7
        results[label+' '+line.get_gid()]={'n':len(data),'max_coordinate_error':float(error)}
    plt.close(fig)
(root/'research/ch28-results.json').write_text(json.dumps(results,indent=2))
print(json.dumps(results,indent=2))
