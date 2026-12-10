from pathlib import Path
import json
import math
import platform
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
E_CHARGE = 1.602176634e-19
EPS0 = 8.8541878188e-12
COULOMB_MEV_FM = E_CHARGE**2/(4*math.pi*EPS0)/(E_CHARGE*1e6)*1e15
plt.rcParams.update({
    "figure.facecolor":"#11161c", "axes.facecolor":"#11161c",
    "axes.edgecolor":"#b0bdcb", "text.color":"#e8edf3",
    "axes.labelcolor":"#e8edf3", "xtick.color":"#b0bdcb",
    "ytick.color":"#b0bdcb", "font.family":"DejaVu Serif",
    "font.size":13, "svg.fonttype":"none"})


def save(fig, name):
    fig.savefig(ROOT/"figures"/name, bbox_inches="tight")
    plt.close(fig)


l1, l2, branch = math.log(2)/4, math.log(2), .8
t = np.linspace(0, 20, 501)
n1 = np.exp(-l1*t)
n2 = branch*l1/(l2-l1)*(np.exp(-l1*t)-np.exp(-l2*t))
fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(t,n1,color="#dec48e",label="Parent N₁/N₀; half-life 4 d")
ax.plot(t,n2,color="#a9d8ef",label="Daughter N₂/N₀; half-life 1 d; branch 0.8")
ax.plot(t,l2*n2/l1,color="#e6a7bd",ls="--",label="Daughter activity / initial parent activity")
ax.set(xlabel="Time (days)",ylabel="Normalized population or activity",ylim=(0,1.05))
ax.grid(alpha=.2);ax.legend(facecolor="#1a232d",labelcolor="#e8edf3")
save(fig,"ch05-decay.svg")

a,b=1.,2.
ecc=math.sqrt(1+(b/a)**2)
phi_inf=math.acos(1/ecc)
p=b*b/a
phi_max=math.acos((1+p/14)/ecc)
phi=np.linspace(-phi_max,phi_max,1001)
r=p/(ecc*np.cos(phi)-1)
rot=phi_inf-math.pi
x=r*np.cos(phi+rot)
y=-r*np.sin(phi+rot)
theta=2*math.atan(a/b)
rmin=a+math.sqrt(a*a+b*b)
xmin=rmin*math.cos(rot);ymin=-rmin*math.sin(rot)
assert abs(r.min()-rmin)<1e-12
assert np.max(np.abs(p/r-(ecc*np.cos(phi)-1)))<1e-13
fig,ax=plt.subplots(figsize=(10,6))
ax.plot(x,y,color="#a9d8ef",lw=2.5,label="Exact repulsive orbit; b/a = 2")
xx=np.linspace(-10,5,200)
ax.plot(xx,0*xx+b,"--",color="#758d9e",lw=1)
ax.plot(xx,(b+math.sin(theta)*xx)/math.cos(theta),"--",color="#758d9e",lw=1)
ax.scatter([0],[0],color="#dec48e",s=60)
ax.text(.18,-.5,"Charge center O",fontsize=12)
ax.plot([0,xmin],[0,ymin],color="#dec48e",lw=1.3)
ax.annotate("rₘᵢₙ",xy=(xmin*.5,ymin*.5),xytext=(.35,1.0),
            arrowprops={"arrowstyle":"-","color":"#dec48e"},color="#dec48e")
ax.annotate("",xy=(-7,b),xytext=(-7,0),
            arrowprops={"arrowstyle":"<->","color":"#e6a7bd"})
ax.text(-7.65,.8,"b",color="#e6a7bd",fontsize=15)
cross_x=(b*math.cos(theta)-b)/math.sin(theta)
arc=np.linspace(0,theta,80)
ax.plot(cross_x+1.1*np.cos(arc),b+1.1*np.sin(arc),color="#dec48e")
ax.text(cross_x+1.3,b+.35,"θ",color="#dec48e",fontsize=16)
for j in [140,780]:
    ax.annotate("",xy=(x[j+16],y[j+16]),xytext=(x[j],y[j]),
                arrowprops={"arrowstyle":"->","color":"#a9d8ef","lw":2})
ax.set(xlabel="x/a",ylabel="y/a",xlim=(-10,5),ylim=(-1,10))
ax.set_aspect("equal");ax.grid(alpha=.15)
ax.legend(loc="upper left",facecolor="#1a232d",labelcolor="#e8edf3")
save(fig,"ch05-orbit.svg")

angles=np.array([150,135,120,105,75,60],dtype=float)
withfoil=np.array([4.95,8.3,10.3,10.6,28.6,69.2])
without=np.array([.2,2.6,3.8,.6,0,.3])
decay_factor=.683
corrected=(withfoil-without)/decay_factor
reduced=corrected*np.sin(np.deg2rad(angles)/2)**4
fig,axes=plt.subplots(1,2,figsize=(11,5))
ang=np.linspace(5,175,500)
shape=1/np.sin(np.deg2rad(ang)/2)**4
axes[0].semilogy(ang,shape,color="#dec48e",lw=2)
axes[0].set(xlabel="CM angle θ (degrees)",ylabel="Rutherford angular factor csc⁴(θ/2)")
axes[1].scatter(angles,reduced,color="#a9d8ef",s=50)
axes[1].set(xlabel="Laboratory angle Θ (degrees)",ylabel="Corrected rate × sin⁴(Θ/2) (min⁻¹)",
            ylim=(0,8),title="Geiger–Marsden 1913, Table I: silver")
for ax in axes:ax.grid(alpha=.2)
fig.tight_layout();save(fig,"ch05-angle-data.svg")

fig,ax=plt.subplots(figsize=(10,5))
R=4.;th=math.pi/4
ax.plot([-5,0],[0,0],color="#a9d8ef",lw=3)
ax.annotate("",xy=(-.5,0),xytext=(-2,0),arrowprops={"arrowstyle":"->","color":"#a9d8ef"})
ax.plot([0,0],[-.65,.65],color="#dec48e",lw=5)
ax.text(-.25,-1.05,"Thin foil",ha="center")
ax.text(-3.4,.3,"Incident beam")
det=np.array([R*math.cos(th),R*math.sin(th)])
normal=np.array([-math.sin(th),math.cos(th)])
ax.plot([0,det[0]],[0,det[1]],color="#a9d8ef",lw=2)
ax.plot([det[0]-.3*normal[0],det[0]+.3*normal[0]],
        [det[1]-.3*normal[1],det[1]+.3*normal[1]],color="#e6a7bd",lw=7)
ax.text(det[0]+.4,det[1]+.2,"Detector area Aᴅ",fontsize=12)
for sign in [-1,1]:
    end=det+sign*.3*normal
    assert abs(float(np.dot(end-det,det)))<1e-12
    ax.plot([0,end[0]],[0,end[1]],"--",color="#758d9e",lw=1)
arc=np.linspace(0,th,80)
ax.plot(np.cos(arc),np.sin(arc),color="#dec48e")
ax.text(1.12,.35,"Θ",color="#dec48e",fontsize=16)
ax.text(1.0,1.8,"R",color="#a9d8ef",fontsize=15)
ax.plot([0,4],[0,0],"--",color="#758d9e",lw=1)
ax.set(xlim=(-5.5,5),ylim=(-1.5,4.2),xlabel="Schematic lengths (arbitrary units)")
ax.set_aspect("equal");ax.set_yticks([])
save(fig,"ch05-measurement.svg")

z,Z,energy=2,79,5.
kappa=z*Z*COULOMB_MEV_FM
scale=kappa/(4*energy)
sigma45=scale**2/math.sin(math.pi/8)**4
sigma90=scale**2/math.sin(math.pi/4)**4
area_above90=math.pi*(kappa/(2*energy))**2
incident,areal,solid,efficiency=1e10,1e22,.01,.85
expected=incident*areal*sigma45*1e-30*solid*efficiency
tpeak=math.log(l2/l1)/(l2-l1)
recovery=1-math.exp(-math.log(2))
results={
 "environment":{"python":platform.python_version(),"numpy":np.__version__,
                "matplotlib":matplotlib.__version__,"precision":"IEEE754binary64"},
 "constants":{"e_C_exact":E_CHARGE,"epsilon0_F_m":EPS0,
              "epsilon0_source":"https://physics.nist.gov/cuu/Constants/Table/allascii.txt",
              "e2_over_4piepsilon0_MeV_fm":COULOMB_MEV_FM},
 "decay":{"parent_half_days":4,"daughter_half_days":1,"branch":branch,
          "lambda_parent_perday":l1,"lambda_daughter_perday":l2,
          "daughter_peak_days":tpeak,"daughter_peak_N_over_N0":float(branch*l1/(l2-l1)*(math.exp(-l1*tpeak)-math.exp(-l2*tpeak))),
          "rows":[{"day":d,"parent":math.exp(-l1*d),"daughter":branch*l1/(l2-l1)*(math.exp(-l1*d)-math.exp(-l2*d))} for d in [0,1,4,8,16]]},
 "orbit":{"a":a,"b":b,"eccentricity":ecc,"theta_degrees":math.degrees(theta),
          "rmin_over_a":rmin,"samplepoints":len(phi),"max_orbit_residual":float(np.max(np.abs(p/r-(ecc*np.cos(phi)-1))))},
 "historical_tableI":{"source":"GeigerMarsden1913p609TableI",
   "angles_degrees":angles.tolist(),"withfoil_permin":withfoil.tolist(),
   "withoutfoil_permin":without.tolist(),"decay_factor":decay_factor,
   "corrected_rates_permin":corrected.tolist(),"reduced_rates_permin":reduced.tolist(),
   "range_reduced":[float(min(reduced)),float(max(reduced))],
   "uncertainty":"Observation durations perrow nottranscribed; no reconstructed errorbars or significance"},
 "modern_scattering_example":{"z":z,"Z":Z,"E_CM_MeV":energy,"infinite_target_mass_model":True,
   "kappa_MeV_fm":kappa,"r_headon_fm":kappa/energy,
   "differential45_fm2_sr":sigma45,"differential90_fm2_sr":sigma90,
   "integrated_above90_fm2":area_above90,"incident":incident,"areal_m-2":areal,
   "solidangle_sr":solid,"efficiency":efficiency,"expected_detected_count":expected,
   "ideal_poisson_relative_Z_error":1/(2*math.sqrt(expected))},
 "thin_gold_kinematics":{"mass_ratio_model":4/197,"Ecm_over_Elab":197/201},
 "checks":{"binomial_recovery_at_onehalflife":recovery}
}
assert abs(tpeak-8/3)<1e-13
assert sigma45>sigma90>0
assert min(reduced)>5 and max(reduced)<6.5
(ROOT/"code/ch05-results.json").write_text(json.dumps(results,indent=2)+"\n",encoding="utf-8")
print(json.dumps(results,indent=2))
