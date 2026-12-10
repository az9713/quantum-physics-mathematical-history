"""Finite calculations and figures for Chapter 12; no manuscript prose generation."""
from pathlib import Path
from functools import lru_cache
from collections import defaultdict
import hashlib
import itertools
import json
import math
import platform
import numpy as np
import sympy as sp
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
FIG = ROOT / 'figures'
OUT = ROOT / 'research'
checks = 0

def check(condition):
    global checks
    assert condition
    checks += 1

def add(*polys):
    ans = defaultdict(lambda: sp.S.Zero)
    for p in polys:
        for k, v in p.items():
            ans[k] += v
    return {k: sp.expand(v) for k, v in ans.items() if sp.expand(v) != 0}

def scale(p, c):
    return {k: sp.expand(c*v) for k, v in p.items() if sp.expand(c*v) != 0}

@lru_cache(None)
def normal(w):
    at = w.find('PQ')
    if at < 0:
        return {(w.count('Q'), w.count('P')): sp.S.One}
    return add(normal(w[:at]+'QP'+w[at+2:]), scale(normal(w[:at]+w[at+2:]), -sp.I))

def cyclic(w, letter):
    return add(*(normal(w[j+1:]+w[:j]) for j, c in enumerate(w) if c == letter))

def deriv(p, letter):
    ans = {}
    for (a, b), c in p.items():
        if letter == 'Q' and a:
            ans[(a-1,b)] = a*c
        if letter == 'P' and b:
            ans[(a,b-1)] = b*c
    return ans

def multiply(p, q):
    return add(*(scale(normal('Q'*a+'P'*b+'Q'*c+'P'*d), v*u)
                 for (a,b), v in p.items() for (c,d), u in q.items()))

def comm(p, q):
    return add(multiply(p,q), scale(multiply(q,p),-1))

Q, P = normal('Q'), normal('P')
for n in range(9):
    for letters in itertools.product('QP', repeat=n):
        w = ''.join(letters)
        f = normal(w)
        check(comm(f,P) == scale(deriv(f,'Q'),sp.I))
        check(comm(f,Q) == scale(deriv(f,'P'),-sp.I))
        cp,cq = cyclic(w,'P'),cyclic(w,'Q')
        check(add(comm(P,cp),comm(Q,cq)) == {})
        check(add(deriv(cp,'Q'),scale(deriv(cq,'P'),-1)) == {})

for r in range(7):
    for s in range(7):
        b = scale(add(*(normal('P'*(s-l)+'Q'*r+'P'*l) for l in range(s+1))),sp.Rational(1,s+1))
        alt = scale(add(*(normal('Q'*(r-j)+'P'*s+'Q'*j) for j in range(r+1))),sp.Rational(1,r+1))
        check(b == alt)
        check(scale(comm(b,Q),sp.I) == cyclic('P'*s+'Q'*r,'P'))
        check(scale(comm(b,P),sp.I) == scale(cyclic('P'*s+'Q'*r,'Q'),-1))
        check(deriv(b,'P') == cyclic('P'*s+'Q'*r,'P'))
        check(deriv(b,'Q') == cyclic('P'*s+'Q'*r,'Q'))

b22 = scale(add(normal('PPQQ'),normal('PQQP'),normal('QQPP')),sp.Rational(1,3))
words = sorted(set(''.join(w) for w in itertools.permutations('PPQQ')))
w22 = scale(add(*(normal(w) for w in words)),sp.Rational(1,6))
check(add(b22,scale(w22,-1)) == {(0,0): -sp.Rational(1,6)})

# Independently substitute a formal eigenvector through order three into Hψ=Eψ.
levels = list(map(sp.Integer,[0,2,5,9]))
V = sp.Matrix([[1,2,0,1],[2,-1,3,0],[0,3,2,2],[1,0,2,-2]])
for n in range(4):
    e = sp.eye(4)[:,n]
    delta = {k:levels[n]-levels[k] for k in range(4) if k != n}
    v = sp.Matrix([V[k,n]/delta[k] if k != n else 0 for k in range(4)])
    e1 = V[n,n]
    e2 = (V*v)[n]
    w = sp.Matrix([((V*v)[k]-e1*v[k])/delta[k] if k != n else 0 for k in range(4)])
    e3 = sum(V[n,k]*V[k,l]*V[l,n]/(delta[k]*delta[l])
             for k in delta for l in delta)-e1*sum(V[n,k]**2/delta[k]**2 for k in delta)
    z = sp.Matrix([((V*w)[k]-e1*w[k]-e2*v[k])/delta[k] if k != n else 0 for k in range(4)])
    for coeff,prev,energy in [(v,e,e1),(w,v,e2),(z,w,e3)]:
        order = 1 if coeff is v else (2 if coeff is w else 3)
        residual=(sp.diag(*levels)-levels[n]*sp.eye(4))*coeff+V*prev
        if order == 1:residual -= e1*e
        elif order == 2:residual -= e1*v+e2*e
        else:residual -= e1*w+e2*v+e3*e
        check(residual == sp.zeros(4,1))

def oscillator(n):
    a = np.zeros((n,n),dtype=complex)
    for k in range(1,n):
        a[k-1,k] = math.sqrt(k)
    return a

cutoffs = {}
for n in [4,8,16,32,64]:
    a = oscillator(n)
    c = [email omitted]().T-a.conj().T@a
    expected = np.ones(n);expected[-1] -= n
    check(np.allclose(np.diag(c),expected,rtol=0,atol=3e-14))
    check(abs(np.trace(c)) < 1e-13)
    cutoffs[str(n)] = {'last_entry':float(c[-1,-1].real),'trace':float(np.trace(c).real)}

def window(m,f):
    indices = np.arange(m)
    r = indices[None,:]-indices[:,None]
    gamma = f*np.sinc(f*r)*np.exp(1j*np.pi*f*r)
    tr2 = float(np.trace(gamma@gamma).real)
    rr = np.arange(1,m)
    formula = m*f*f+2/np.pi**2*np.sum((m-rr)*np.sin(np.pi*rr*f)**2/rr**2)
    check(abs(tr2-formula) < 3e-12)
    check(np.allclose(gamma,gamma.conj().T))
    check(np.linalg.eigvalsh(gamma).min() > -1e-13)
    check(np.linalg.eigvalsh(gamma).max() < 1+1e-13)
    bound = 2/np.pi**2*(m/(m-1)+1+math.log(m-1))
    check(-1e-12 <= m*f-tr2 <= bound+1e-12)
    return tr2,bound

window_values = {}
for f in [.1,.25,.5,.9]:
    for m in [2,4,8,16,32,64,128]:
        tr2,bound = window(m,f)
        window_values[f'{m},{f}'] = {'trace_gamma2':tr2,'ratio':tr2/(m*f),'deficit_bound':bound}

# Independent finite occupation sum of the two-mode fourth-moment formula.
rho,occupation = .5,.1
r = occupation/(1+occupation)
cut = 32
a = oscillator(cut)
ident = np.eye(cut)
a1,a2 = np.kron(a,ident),np.kron(ident,a)
F = a1.conj().T@a1+a2.conj().T@a2+rho*(a1.conj().T@a2+a2.conj().T@a1)
weights = np.outer((1-r)*r**np.arange(cut),(1-r)*r**np.arange(cut)).ravel()
mean = float(np.dot(weights,np.diag(F).real))
var = float(np.dot(weights,np.sum(abs(F)**2,axis=1))-mean**2)
expected_var = 2*(1+rho*rho)*occupation*(1+occupation)
check(abs(var-expected_var) < 2e-14)

plt.rcParams.update({'figure.facecolor':'#111827','axes.facecolor':'#111827',
 'savefig.facecolor':'#111827','text.color':'#e5e7eb','axes.labelcolor':'#e5e7eb',
 'xtick.color':'#cbd5e1','ytick.color':'#cbd5e1','axes.edgecolor':'#64748b',
 'font.size':12,'svg.fonttype':'none','axes.grid':True,'grid.alpha':.18,
 'grid.color':'#94a3b8','legend.facecolor':'#111827','legend.edgecolor':'#64748b'})
fig,axs = plt.subplots(1,3,figsize=(12,3.6),layout='constrained')
for ax,n in zip(axs,[4,8,16]):
    vals = np.ones(n);vals[-1] -= n
    ax.bar(np.arange(n),vals,color=['#67e8f9']*(n-1)+['#fda4af'],width=.72)
    ax.axhline(0,color='#cbd5e1',lw=.7)
    ax.set(title=f'N = {n} labels',xlabel='occupation label n',ylabel='commutator diagonal')
    ax.set_xticks([0,n-1]);ax.set_yticks([1,0,1-n])
fig.savefig(FIG/'ch12-cutoff.svg');fig.savefig(OUT/'ch12-cutoff-preview.png',dpi=130);plt.close(fig)

eta = np.linspace(-.96,.96,501)
wp,wm = np.sqrt(1+eta),np.sqrt(1-eta)
fig,axs = plt.subplots(1,2,figsize=(12,4),layout='constrained')
axs[0].plot(eta,wp,color='#67e8f9',label='ω₊ / ω₀')
axs[0].plot(eta,wm,color='#fda4af',label='ω₋ / ω₀')
axs[0].set(xlabel='η = g / ω₀²',ylabel='normal-mode frequency / ω₀',title='Positive restoring forces: |η| < 1')
axs[1].plot(eta,1.5*wp+.5*wm,color='#67e8f9',label='E₁,₀ / (ℏω₀)')
axs[1].plot(eta,.5*wp+1.5*wm,color='#fda4af',label='E₀,₁ / (ℏω₀)')
axs[1].plot(eta,2+eta/2,'--',color='#67e8f9',alpha=.65,label='first-order tangents')
axs[1].plot(eta,2-eta/2,'--',color='#fda4af',alpha=.65)
axs[1].set(xlabel='η = g / ω₀²',ylabel='energy / (ℏω₀)',title='Degenerate states split')
for ax in axs:ax.legend(fontsize=10)
fig.savefig(FIG/'ch12-modes.svg');fig.savefig(OUT/'ch12-modes-preview.png',dpi=130);plt.close(fig)

ms = np.array([2**j for j in range(1,13)])
ratios,bounds = [],[]
f=.25
for m in ms:
    rr = np.arange(1,m)
    tr2 = m*f*f+2/np.pi**2*np.sum((m-rr)*np.sin(np.pi*rr*f)**2/rr**2)
    ratios.append(tr2/(m*f))
    bound=2/np.pi**2*(m/(m-1)+1+math.log(m-1))
    bounds.append(max(0,1-bound/(m*f)))
ns = np.geomspace(.01,10,250)
fig,axs = plt.subplots(1,2,figsize=(12,4),layout='constrained')
axs[0].semilogx(ms,ratios,'o-',color='#67e8f9',label='exact finite window')
axs[0].semilogx(ms,bounds,'--',color='#fda4af',label='rigorous lower bound')
axs[0].axhline(1,color='#cbd5e1',lw=.8)
axs[0].set(xlabel='number of retained modes M',ylabel='Tr(Γ²) / (Mf)',ylim=(0,1.06),title='Spatial boundary correction, f = ¼')
axs[1].loglog(ns,ns*(1+ns),color='#67e8f9',label='canonical: n̄(1+n̄)')
axs[1].loglog(ns,ns**2,color='#fda4af',label='commuting Gaussian: n̄²')
axs[1].set(xlabel='mean occupation n̄',ylabel='variance / [ε² Tr(Γ²)]',title='A linear fluctuation term')
for ax in axs:ax.legend(fontsize=10)
fig.savefig(FIG/'ch12-fluctuations.svg');fig.savefig(OUT/'ch12-fluctuations-preview.png',dpi=130);plt.close(fig)

eta_problem=.6
plus,minus=math.sqrt(1+eta_problem),math.sqrt(1-eta_problem)
result={'environment':{'python':platform.python_version(),'numpy':np.__version__,'sympy':sp.__version__,'matplotlib':matplotlib.__version__},
 'units':'Dimensionless plots; energies scaled by ħω0, frequencies by ω0; algebra checks ħ=1.',
 'tolerances':{'normal_order':'exact SymPy rational Gaussian coefficients','matrix_diagonal':3e-14,'window_formula':3e-12,'thermal_variance':2e-14},
 'assertions_passed':checks,'normal_order_words_through_length':8,'born_jordan_exponents_through':6,
 'cutoffs':cutoffs,'spatial_windows':window_values,
 'problem_modes_eta_0.6':{'omega_plus_over_omega0':plus,'omega_minus_over_omega0':minus,
 'ground_energy_over_hbaromega0':(plus+minus)/2,'E10_over_hbaromega0':(3*plus+minus)/2,'E01_over_hbaromega0':(plus+3*minus)/2},
 'problem_two_mode_noise':{'rho':rho,'mean_occupation':occupation,'occupation_cutoff':cut,'mean_F_over_epsilon':mean,
 'variance_F_over_epsilon2':var,'analytic_variance':expected_var,'classical_variance':2*(1+rho*rho)*occupation**2},
 'source_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (ROOT/'sources/primary').glob('ch12*.pdf')}}
(OUT/'ch12-computation-results.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps({'assertions':checks,'modes':result['problem_modes_eta_0.6'],'noise':result['problem_two_mode_noise'],'window16_quarter':window_values['16,0.25']},indent=2))
