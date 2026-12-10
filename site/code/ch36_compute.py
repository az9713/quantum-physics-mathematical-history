"""Reproduce both C36 figures, including every plotted datum; run from any directory."""
from pathlib import Path
import hashlib,json,platform,sys,itertools
import numpy as np
import scipy
from scipy.optimize import brentq,root
from scipy.integrate import quad
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
B=Path(__file__).resolve().parents[1]
R=B/'research';F=B/'figures'
out={'python':sys.version,'platform':platform.platform(),'versions':dict(numpy=np.__version__,scipy=scipy.__version__,matplotlib=mpl.__version__),'precision':'float64/complex128','units':'pair x=kL/2, t=r/L, V=cL. Gas: nu=1, momenta and c in units nu, energies per length in hbar^2 nu^3/(2m).','tolerance':{'algebra':2e-10,'roots':2e-12,'probability':4e-13}}
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def check(x,t=2e-10):
    e=float(np.max(np.abs(x)))
    assert e<t,(e,t)
    return e
mpl.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'c36','path.simplify':False,'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'text.color':'#ebf1fa','axes.labelcolor':'#ebf1fa','xtick.color':'#ceddef','ytick.color':'#ceddef','axes.edgecolor':'#738da7','figure.facecolor':'#101a29','axes.facecolor':'#101a29','grid.color':'#273c52','axes.grid':True,'axes.axisbelow':True,'legend.frameon':False,'lines.linewidth':2})
colors=['#66ded0','#ffbd6a','#c49efa','#ef809d']
def panels():
    fig,ax=plt.subplots(1,2,figsize=(11,4.7))
    fig.subplots_adjust(left=.077,right=.977,top=.86,bottom=.19,wspace=.26)
    return fig,ax
def save(fig,name,spec):
    f=F/f'ch36-{name}.svg'
    fig.savefig(f,metadata={'Date':None})
    fig.savefig(R/f'ch36-{name}.png',dpi=115);plt.close(fig)
    out[name]={'file':f.name,'sha':digest(f),'curves':spec}
def pair(g):
    return brentq(lambda x:4*x*np.tan(x)-g,0,np.pi/2-1e-9,xtol=1e-15)
def shape(t,x):return np.cos(2*x*(t-.5))**2/(.5+.5*np.sinc(2*x/np.pi))
fig,(a,b)=panels();gvals=[.5,4.,20.,100.]
t=np.linspace(0,1,301);pairdata=[]
for g,col in zip(gvals,colors):
    x=pair(g);y=shape(t,x)
    check(4*x*np.sin(x)-g*np.cos(x));check(quad(lambda s:shape(s,x),0,1)[0]-1,4e-13)
    a.plot(t,y,color=col,label=f'cL = {g:g}')
    pairdata.append(dict(cL=g,root=x,probability=y.tolist()))
a.set(xlim=(0,1),ylim=(0,2.12),xlabel='Relative coordinate  r / L',ylabel='Probability density  L p(r)',title='A.  The contact hole');a.legend(ncol=2,loc='lower center',fontsize=9,columnspacing=.9)
# Put legends outside occupied data.
a.get_legend().remove();a.legend(loc='upper center',ncol=4,bbox_to_anchor=(.50,-.17),fontsize=8,columnspacing=.85,handlelength=1.6)
gs=np.geomspace(.05,1000,301);xr=np.array([pair(g) for g in gs]);en=(2*xr/np.pi)**2
b.semilogx(gs,en,color=colors[0],label='Ground energy / hard-core limit')
b.semilogx(gs,shape(0,xr),color=colors[1],label='Contact density  L p(0)')
b.set(xlim=(.05,1000),ylim=(-.035,1.04),xlabel='Dimensionless coupling  cL',ylabel='Dimensionless ratio',title='B.  Energy rises as contact falls')
b.legend(loc='upper center',ncol=2,bbox_to_anchor=(.5,-.17),fontsize=8,columnspacing=.85,handlelength=1.6)
check(4*xr*np.sin(xr)-gs*np.cos(xr),2e-12)
check(shape(0,xr)-2*xr/(np.tan(xr)+xr/np.cos(xr)**2))
save(fig,'pair',dict(t=t.tolist(),data=pairdata,g=gs.tolist(),normalized_energy=en.tolist(),contact=shape(0,xr).tolist()))
def scalar(N,c):
    s=(np.arange(N)+.5)/N; source=2*np.pi*(s-.5);k=source.copy()
    for _ in range(24):
        d=k[:,None]-k
        res=k+(2*np.arctan(d/c)).mean(axis=1)-source
        if max(abs(res))<4e-14:break
        W=2*c/(c*c+d*d)/N
        k-=np.linalg.solve(np.diag(1+W.sum(axis=1))-W,res)
    check(res,2e-12);check(k+k[::-1])
    assert np.all(np.diff(k)>0)
    # Compare exponentiated equation, without logarithms or a self factor.
    Q=(d+1j*c)/(d-1j*c);np.fill_diagonal(Q,1)
    check(np.exp(1j*N*k)-Q.prod(axis=1))
    return s,k,float(max(abs(res)))
fig,(a,b)=panels();Ns=[4,12,48,192]; spec=[];ggrid=np.geomspace(.1,100,85)
for n,col,mark in zip(Ns,colors,['o','s','^',None]):
    s,k,e=scalar(n,2.)
    E=[];err=[e]
    for g in ggrid:
        _,q,r=scalar(n,g);E.append(float(q@q/n));err.append(r)
    assert all(np.diff(E)>0)
    spec.append(dict(N=n,s=s.tolist(),k=k.tolist(),energy=E,max_res=max(err)))
    a.plot(s,k,color=col,label=f'N = {n}',marker=mark,linestyle='none' if mark else '-',markersize={4:7,12:5,48:3,192:2}[n],zorder=10-Ns.index(n))
    b.semilogx(ggrid,E,color=col,label=f'N = {n}',linestyle=['-', '--', ':', '-.'][Ns.index(n)])
a.set(xlim=(0,1),ylim=(-2.05,2.05),xlabel='Fractional index  (j − ½) / N',ylabel='Wave number  kⱼ / ν',title='A.  Ordered roots at  c / ν = 2')
a.set_ylabel('Wave number  k(j) / ν')
a.legend(loc='upper left',fontsize=9)
b.set(xlim=(.1,100),ylim=(0,3.53),xlabel='Dimensionless coupling  c / ν',ylabel='Scaled energy per length',title='B.  Fixed-density ground energies')
b.axhline(np.pi**2/3,color='#c3cedd',ls='--',lw=1)
b.text(.13,3.12,'Infinite-repulsion bulk limit',fontsize=8)
b.legend(loc='lower right',fontsize=9)
save(fig,'roots',dict(c_over_nu=ggrid.tolist(),finite=spec,bulk=np.pi**2/3))
def swap(N,i,j):
    p=list(range(N));p[i],p[j]=p[j],p[i]
    return np.eye(2**N).reshape([2]*(2*N)).transpose(p+list(range(N,2*N))).reshape(2**N,2**N)
def Rmat(N,a,b,z,c,eta=-1):return (z*np.eye(2**N)-1j*eta*c*swap(N,a,b))/(z+1j*c)
def mon(k,z,c):
    N=len(k);dim=2**N;T=np.eye(2*dim,dtype=complex)
    for i,x in enumerate(k):
        T=((z-x)*np.eye(2*dim)+1j*c*swap(N+1,0,i+1))@T
    return T.reshape(2,dim,2,dim).transpose(0,2,1,3)
def transfer(k,z,c):
    T=mon(k,z,c);return (T[0,0]+T[1,1])/np.prod(z-k+1j*c)
res=[]
for c,u,v,sign in itertools.product([-.81,1.3],[-2.1,.31],[.8,1.74],[-1,1]):
    X,Y,Z=[Rmat(3,i,j,z,c,sign)for i,j,z in [(0,1,u),(0,2,u+v),(1,2,v)]]
    res.append(check(X@Y@Z-Z@Y@X));check(X.conj()[email omitted](8))
    S=lambda i,x:sign*swap(3,i,i+1)@Rmat(3,i,i+1,x,c,sign)
    check(S(0,v)@S(1,u+v)@S(0,u)-S(1,u)@S(0,u+v)@S(1,v))
out['YBE']=dict(cases=len(res),maximum=max(res))
def solve_sector(N,M,c):
    L=N
    I=np.arange(N)-(N-1)/2+(.5 if (M-N+1)%2 else 0)
    J=np.arange(M)-(M-1)/2+(.5 if (N-2*M+2)%2 else 0)
    def eq(x):
        k=x[:N];lam=x[N:]
        D=2*np.arctan(2*(k[:,None]-lam)/c)
        return np.r_[L*k+D.sum(axis=1)-2*np.pi*I,-D.sum(axis=0)-(2*np.arctan((lam[:,None]-lam)/c)).sum(axis=1)-2*np.pi*J]
    sol=root(eq,np.r_[2*np.pi*I/L,J],tol=1e-12)
    assert sol.success
    k,lam=sol.x[:N],sol.x[N:];check(eq(sol.x))
    seed=np.eye(2**N,dtype=complex)[:,0]
    for t in lam:seed=mon(k,t-1j*c/2,c)[0,1]@seed
    weight=float(np.linalg.norm(seed));assert weight>1e-6;seed/=weight
    tests=[]
    for j,z in enumerate(k):
        T=transfer(k,z,c);prod=np.eye(2**N)
        for i in list(range(j+1,N))+list(range(j)):
            prod=Rmat(N,j,i,z-k[i],c)@prod
        tests.extend([check(T-prod),check([email omitted](-1j*z*L)*seed)])
    # Every permutation and every seam, independent expansion over paths.
    init=tuple(range(N));vec={init:seed};queue=[init]
    while queue:
        w=queue.pop();v=vec[w]
        for i in range(N-1):
            d=k[w[i]]-k[w[i+1]];P=swap(N,i,i+1)
            b=((-d*P-1j*c*np.eye(2**N))@v)/(d+1j*c)
            tests.extend([check((v+b)+P@(v+b)),check(1j*d/2*((b-v)-P@(b-v))-c*(b+v))])
            t=w[:i]+(w[i+1],w[i])+w[i+2:]
            if t in vec:tests.append(check(vec[t]-b))
            else:vec[t]=b;queue.append(t)
    for w,v in vec.items():
        rotated=np.moveaxis(v.reshape([2]*N),0,-1).ravel()
        tests.append(check(np.exp(1j*k[w[0]]*L)*vec[w[1:]+w[:1]]-(-1)**(N-1)*rotated))
    return dict(N=N,M=M,c=c,L=L,I=I.tolist(),J=J.tolist(),k=k.tolist(),Lam=lam.tolist(),weight=weight,checks=len(tests),res=max(tests))
out['nested']=[solve_sector(n,m,c) for n,m in [(2,1),(3,1),(4,2),(5,2)] for c in (1.2,3.7)]
out['script_sha']=digest(Path(__file__))
(R/'ch36-results.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),'utf8')
print(out['YBE'],[(x['N'],x['M'],x['checks'],x['res'])for x in out['nested']])

