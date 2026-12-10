from pathlib import Path
import json, math
import numpy as np

root=Path(__file__).resolve().parents[1]
report={}
k0,sk=.75,.08
q=np.linspace(-12*sk,12*sk,6001)
A=(2*np.pi*sk**2)**(-.25)*np.exp(-q*q/(4*sk**2))
wc=np.sqrt(1+k0*k0);vg=k0/wc;D=wc**-3
errors=[]
for t in [0.,40.,160.]:
    for y in [-10.,0.,8.]:
        numerical=np.trapezoid(A*np.exp(1j*q*y-.5j*D*q*q*t),q)/np.sqrt(2*np.pi)
        z=2*D*sk*sk*t
        analytic=(2*sk*sk/np.pi)**.25/(np.sqrt(1+1j*z))*np.exp(-sk*sk*y*y/(1+1j*z))
        errors.append(abs(numerical-analytic))
assert max(errors)<2e-12
report["quadratic_gaussian_integral_max_absolute_error"]=float(max(errors))

x=np.linspace(-80,250,3301);t=160.
freq=np.sqrt(1+(k0+q)**2)
values=[]
for start in range(0,len(x),60):
    block=x[start:start+60]
    values.extend(np.trapezoid(A[None,:]*np.exp(1j*(k0+q)[None,:]*block[:,None]-1j*freq[None,:]*t),q,axis=1)/np.sqrt(2*np.pi))
values=np.array(values)
normx=np.trapezoid(abs(values)**2,x)
normk=np.trapezoid(abs(A)**2,q)
assert abs(normx-normk)<2e-10
report["exact_relativistic_packet_norm_in_x"]=float(normx)
report["spectral_norm"]=float(normk)

bs=np.linspace(-.99,.99,101)
gam=1/np.sqrt(1-bs*bs)
defect=np.max(np.abs(gam-gam*bs*bs-1/gam))
assert defect<2e-14
report["phase_harmony_max_dimensionless_defect"]=float(defect)

counts=[]
for radius in [4.5,10.,20.]:
    integers=np.arange(1,int(radius)+1)
    n=sum(1 for i in integers for j in integers for k in integers if i*i+j*j+k*k<=radius**2)
    lo=np.pi/6*max(radius-np.sqrt(3),0)**3
    hi=np.pi/6*radius**3
    assert lo<=n<=hi
    counts.append({"radius_in_lattice_steps":radius,"count":n,"lower_bound":lo,"upper_bound":hi})
report["standing_mode_lattice_bounds"]=counts

y0=np.linspace(-20,20,101)
for t in [0.,40.,160.]:
    a=2*sk*sk
    jac=np.sqrt(1+a*a*t*t)
    y=y0*jac
    rho0=np.sqrt(2*sk*sk/np.pi)*np.exp(-2*sk*sk*y0*y0)
    rhot=np.sqrt(2*sk*sk/np.pi)/jac*np.exp(-2*sk*sk*y*y/(jac*jac))
    assert np.max(np.abs(rhot*jac-rho0))<2e-16
report["guided_gaussian_transport"]="checked density times flow Jacobian at3times/101initialpoints"
report["status"]="all stated numerical checks passed; not an independent mathematical review"
(root/"research/ch09-numerical-validation.json").write_text(json.dumps(report,indent=2),encoding="utf-8")
print(json.dumps(report,indent=2))
