"""C07 computed teaching models; no historical observations are plotted."""
from pathlib import Path
import json
import sys
import numpy as np
from scipy.integrate import solve_ivp
import scipy
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

ROOT = Path(__file__).resolve().parents[1]
plt.rcParams.update({'svg.fonttype':'none','font.family':'DejaVu Sans',
                     'figure.facecolor':'#11161c','axes.facecolor':'#11161c',
                     'axes.edgecolor':'#a9b9c9','text.color':'#e8edf3',
                     'axes.labelcolor':'#e8edf3','xtick.color':'#b0bdcb',
                     'ytick.color':'#b0bdcb','font.size':10})

S = 5.0
eps0 = 0.1
wmin, wmax, k1, k2 = 1.0, 2.0, 0.2, 0.0
a1, a2 = k1/wmin, k2/wmin+k1*k1/(wmin*wmin)
d, upper = wmin-eps0*a1/2, wmax+eps0*a1/2
bound_b = k1+eps0*a2/2+a1*upper
bound_c = a1/d+S*(a2/(2*d)+a1*bound_b/(2*d*d))
assert d > 0
slow = np.linspace(0,S,10001)
curves, records = [], []
for eps in [0.1,0.05,0.025]:
    time = slow/eps
    def rhs(t,y):
        w=1.0+0.2*eps*t
        return [y[1],-w*w*y[0]]
    sol = solve_ivp(rhs,[0,S/eps],[0.0,np.sqrt(2.0)],t_eval=time,
                    method='DOP853',rtol=1e-12,atol=1e-13,max_step=0.1)
    fine = solve_ivp(rhs,[0,S/eps],[0.0,np.sqrt(2.0)],t_eval=time,
                     method='DOP853',rtol=3e-14,atol=3e-15,max_step=0.05)
    assert sol.success and fine.success
    w=1.0+0.2*slow
    energy=(fine.y[1]**2+w*w*fine.y[0]**2)/2
    action=energy/w
    coarse_action=(sol.y[1]**2+w*w*sol.y[0]**2)/(2*w)
    sample_log_error=float(np.max(np.abs(np.log(action))))
    refinement_difference=float(np.max(np.abs(action-coarse_action)))
    assert refinement_difference<1e-8
    assert sample_log_error<bound_c*eps
    records.append({'epsilon':eps,'sample_count':len(slow),
                    'largest_sampled_abs_log_action_ratio':sample_log_error,
                    'proved_uniform_log_bound':bound_c*eps,
                    'final_energy_ratio':float(energy[-1]),
                    'final_action_ratio':float(action[-1]),
                    'action_refinement_difference':refinement_difference})
    curves.append((eps,energy,action))

fig,axs=plt.subplots(1,2,figsize=(11.2,3.8),layout='constrained')
colors=['#a9d8ef','#dec48e','#a6d4b2']
for (eps,energy,action),color in zip(curves,colors):
    axs[0].plot(slow,energy,color=color,label=f'epsilon = {eps:g}',lw=1.1)
    axs[1].plot(slow,np.log(action)/eps,color=color,lw=1.0)
axs[0].plot(slow,1+0.2*slow,'--',color='#a4aebb',label='omega(t)/omega(0)',lw=1)
axs[0].set(xlabel='Slow time s = epsilon t (seconds)',ylabel='Energy E(t)/E(0)')
axs[1].axhline(bound_c,color='#dec48e',ls='--',lw=1)
axs[1].axhline(-bound_c,color='#dec48e',ls='--',lw=1)
axs[1].set(xlabel='Slow time s (seconds)',ylabel='log[I(t)/I(0)] / epsilon')
axs[0].legend(frameon=False,fontsize=8,labelcolor='#e8edf3')
for ax in axs:ax.grid(alpha=.15);ax.spines[['top','right']].set_visible(False)
fig.savefig(ROOT/'figures/ch07-adiabatic.svg',bbox_inches='tight')
fig.savefig(ROOT/'figures/ch07-adiabatic.png',dpi=160,bbox_inches='tight')
plt.close(fig)
out={'model':'Classical oscillator, mu=1kg,I0=1Js,q0=0; omega(t)=1/s+(0.2/s^2)epsilon t',
     'interpretation':'Numerical samples illustrate but do not prove the uniform theorem.',
     'S_seconds':S,'epsilon0':eps0,'omega_min_per_second':wmin,
     'omega_max_per_second':wmax,'A1_per_second':a1,'A2_per_second_squared':a2,
     'd_per_second':d,'L_per_second':upper,'B_per_second_squared':bound_b,
     'C_dimensionless':bound_c,'records':records,
     'environment':{'python':sys.version,'numpy':np.__version__,'scipy':scipy.__version__,
                    'matplotlib':matplotlib.__version__},
     'integrator':'DOP853; rtol3e-14,atol3e-15,maxstep0.05s; compared with second run'}
fig,axs=plt.subplots(1,2,figsize=(11.2,4.1),layout='constrained')
xgate=0.15
poly=np.array([[0,0],[xgate,0],[1,1-xgate],[1,1],[1-xgate,1],[0,xgate]])
axs[0].add_patch(Polygon(poly,facecolor='#a9d8ef',alpha=.32,edgecolor='#a9d8ef'))
axs[0].plot([0,1],[0,1],color='#dec48e',lw=1)
axs[0].set(xlim=(0,1),ylim=(0,1),xlabel='A time / T',ylabel='B time / T',
           title='Accepted pairs: |B time - A time| <= delta')
axs[0].set_aspect('equal')
x=np.linspace(.0001,.5,2001)
fanos=[]
for n,color in zip([1,10,100],colors):
    fano=1+2*n*(4*x*x-(10/3)*x**3)/(2*x-x*x)
    axs[1].plot(x,fano,color=color,label=f'Expected singles = {n}')
    mu=.75*n*n;var=mu+(7/6)*n**3
    assert abs(var/mu-(1+(14/9)*n))<1e-12
    fanos.append({'expected_singles_each':n,'gate_delta_over_T':.5,
                  'mean_coincidences':mu,'variance_coincidences':var,'fano_factor':var/mu})
axs[1].axhline(1,color='#a4aebb',ls='--',lw=1)
axs[1].set(xlabel='Gate half-width delta / T',ylabel='Coincidence variance / mean',yscale='log')
axs[1].legend(frameon=False,fontsize=8,labelcolor='#e8edf3')
for ax in axs:ax.grid(alpha=.15);ax.spines[['top','right']].set_visible(False)
fig.savefig(ROOT/'figures/ch07-coincidences.svg',bbox_inches='tight')
fig.savefig(ROOT/'figures/ch07-coincidences.png',dpi=160,bbox_inches='tight')
plt.close(fig)
out['coincidence_model']={'null':'Independent Poisson streams; all AB pairs counted',
                          'displayed_band_delta_over_T':xgate,'band_area_fraction':2*xgate-xgate*xgate,
                          'half_record_gate_examples':fanos,
                          'interpretation':'Teaching geometry and exact null moments, not historical detector data'}
(ROOT/'code/ch07-results.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'C':bound_c,'adiabatic_records':records,'coincidence_model':out['coincidence_model']}))
