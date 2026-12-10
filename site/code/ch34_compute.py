"""Reproduce finite-word checks and both plots. Python, NumPy, SciPy, Matplotlib."""
from pathlib import Path
from itertools import product, combinations
import json, re
import numpy as np
from scipy.integrate import quad
from scipy.special import roots_hermitenorm, logsumexp
from scipy.optimize import brentq
import matplotlib as mpl
mpl.use('Agg')
from matplotlib import pyplot as plt
import xml.etree.ElementTree as ET
B=Path(__file__).resolve().parents[1]
mpl.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'EA1975','path.simplify':False,'font.size':13})
def words(n):
    return np.array(list(product((-1.,1.),repeat=n)))
def pairs(s,edges):
    return np.stack([s[:,i]*s[:,j] for i,j in edges],axis=1)
def probs(x):
    return np.exp(x-logsumexp(x,axis=-1,keepdims=True))
def path(n,b):
    k=np.arange(1,n)
    return (1+2*np.sum((1-k/n)*np.tanh(b)**(2*k)))/n
def figure(ylabel,ylim):
    f,a=plt.subplots(figsize=(9.3,5.2))
    f.subplots_adjust(left=.126,right=.967,top=.95,bottom=.16)
    a.set(xlabel='Inverse temperature   J / (kB T)',ylabel=ylabel,ylim=ylim,xlim=(0,5))
    a.grid(color='#e2e8ed');a.set_axisbelow(True)
    return f,a
def save(f,a,key,curves):
    file=B/f'figures/ch34-{key}.svg'
    f.savefig(file,metadata={'Date':None})
    f.savefig(B/f'research/ch34-{key}.png',dpi=110)
    xml=ET.parse(file);worst=0
    for gid,xy in curves.items():
        d=xml.find(".//*[@id='"+gid+"']/{http://www.w3.org/2000/svg}path").get('d')
        vals=np.array(re.findall(r'[-+]?(?:\d+\.?\d*|\.\d+)(?:e[+-]?\d+)?',d),float).reshape(-1,2)
        vals[:,1]=f.get_figheight()*72-vals[:,1]
        recovered=a.transData.inverted().transform(vals*f.dpi/72)
        assert recovered.shape==xy.shape
        worst=max(worst,float(abs(recovered-xy).max()))
    assert worst<1e-7
    out[key+'_svg']=dict(max_coordinate_error=worst,points={k:len(a) for k,a in curves.items()})
    plt.close(f)
out={}
grid=np.linspace(0,5,251)
f,a=figure('Mean squared overlap',(-.025,1.025));curves={}
for n,c in zip([8,32,128,512],['#963f18','#8d4989','#2563a0','#147564']):
    gid=f'path-{n}';y=np.array([path(n,b) for b in grid])
    curves[gid]=np.column_stack([grid,y]);a.plot(grid,y,color=c,lw=2.7,label=f'N = {n}',gid=gid)
    s=words(8);mu=probs(pairs(s,[(i,i+1) for i in range(7)])@np.array([1,-1,1,1,-1,1,-1])*n/100)
    assert abs(mu@((s@s.T/8)**2)@mu-path(8,n/100))<1e-12
a.legend(loc='lower right');save(f,a,'path',curves)
# Gauge, loop, replacement and heat-bath checks
s=words(3);e=[(0,1),(1,2),(2,0)];b=.84
x=b*s@pairs(s,e).T
assert np.allclose(np.exp(x).sum(1),8*np.cosh(b)**3*(1+s.prod(1)*np.tanh(b)**3))
C=probs(x)@pairs(s,e)
p=.33;kernel=np.where(s[:,None,:]==s[None,:,:],1-p/2,p/2).prod(2)
corr=np.diag(C.T@kernel@C)/8
assert np.all(corr<=1-p) and np.all(corr>=0)
out['triangle']=dict(jensen=float(np.log(np.exp(x).sum(1).mean())-logsumexp(x,axis=1).mean()),replaced=corr.tolist())
s=words(2);mu=probs(b*s.prod(1));transition=np.zeros((4,4))
for i,w in enumerate(s):
    for j in range(2):
        transition[i]+=.5*probs(np.where(s[:,j]==w[j],b*s.prod(1),-np.inf))
v=np.tanh(b)
for t in range(17):
    assert abs((s[:,0]*mu)@np.linalg.matrix_power(transition,t)@s[:,0]-sum(((1+k*v)/2)**(t+1) for k in [-1,1]))<1e-12
A=np.sqrt(2/np.pi)
def avg(fun):
    return A*quad(lambda z:np.exp(-z*z/2)*fun(z),0,14,epsabs=1e-12,epsrel=2e-12)[0]
def langevin(x):
    return 1/np.tanh(x)-1/x if x>.002 else x/3-x**3/45+2*x**5/945
def Q(h):
    return avg(lambda z:z*z*langevin(z*np.sqrt(h))**2)
out['EA']={}
for h in [.001,.02,1,10,100,400]:
    q=Q(h);err=q-(h/3-2*h*h/9+h**3/5) if h<1 else 1-q-2*A/np.sqrt(h)+1/h
    out['EA'][h]=[q,err]
    assert abs(1-q-avg(lambda z:z**3*langevin(z*np.sqrt(h)))/np.sqrt(h))<3e-12
def rs(b):
    if b<=1:return 0.,np.log(2.)-b*b/4
    q=brentq(lambda q:avg(lambda z:np.tanh(b*np.sqrt(q)*z)**2)/q-1,1.e-12,1.,xtol=1e-14)
    y=b*np.sqrt(q)
    entropy=avg(lambda z:np.logaddexp(y*z,-y*z)-y*z*np.tanh(y*z))-b*b*(1-q)**2/4
    return q,entropy
out['improvement']={}
for b in (1.25,1.6,2.):
    q,_=rs(b);assert b*b*avg(lambda z:(1-np.tanh(b*np.sqrt(q)*z)**2)**2)>1
    def test(order):
        z,w=roots_hermitenorm(order);w=w/np.sqrt(2*np.pi)
        u=.95;r=q+.02
        X=b*(np.sqrt(q)*z[:,None]+np.sqrt(r-q)*z)
        return float([email omitted](np.cosh(X)**u@w)/u+b*b*((1-r)**2-u*(r*r-q*q))/[email omitted](np.cosh(b*np.sqrt(q)*z))-b*b*(1-q)**2/4)
    x1,x2=test(180),test(280)
    assert x2<0 and abs(x1-x2)<1e-8
    out['improvement'][b]=[x1,x2]
# Same Gaussian samples for all temperatures. Error bars describe each mean separately.
n=8;seed=341975;count=1024;s=words(n);edges=list(combinations(range(n),2))
X=np.random.default_rng(seed).normal(size=(count,len(edges)))@pairs(s,edges).T/np.sqrt(n)
markers=[]
for b in np.linspace(0,5,21):
    logmu=b*X-logsumexp(b*X,axis=1,keepdims=True)
    ent=-np.sum(np.exp(logmu)*logmu,axis=1)/n
    assert ent.min()>=np.log(2)/n-1e-12
    markers.append([float(b),float(ent.mean()),float(ent.std(ddof=1)/np.sqrt(count))])
out['markers']=dict(N=n,seed=seed,samples=count,columns=['b','mean','SE'],values=markers)
q,en=np.array([rs(b) for b in grid]).T
out['zero_entropy_b']=brentq(lambda b:rs(b)[1],1.01,5.)
f,a=figure('Entropy per spin in units of kB',(-.21,.74))
a.axhline(0,color='#435166',lw=1)
curves={}
for mask,c,lab,gid in [(grid<=1,'#136f62','Exact limit through b = 1','high'),(grid>=1,'#ac481d','Symmetric trial above b = 1','trial')]:
    curves[gid]=np.column_stack([grid[mask],en[mask]])
    a.plot(grid[mask],en[mask],lw=2.9,color=c,label=lab,gid=gid)
a.axhline(-1/(2*np.pi),color='#ac481d',ls='--',label='Trial limit  −1/(2π)')
x,y,err=np.array(markers).T
a.errorbar(x,y,yerr=err,fmt='o',color='#245996',ms=4,capsize=3,label='N = 8, 1024 samples ± 1 SE',clip_on=False)
a.legend(fontsize=11,loc='upper right');save(f,a,'entropy',curves)
(B/'research/ch34-results.json').write_text(json.dumps(out,indent=2))
print(out['improvement'],out['zero_entropy_b'])
