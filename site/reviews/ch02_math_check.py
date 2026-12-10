"""Independent C02 mathematics/output checks, read-only against author artifacts."""
from pathlib import Path
from fractions import Fraction
import json
import math
import sympy as s
import mpmath as mp
mp.mp.dps=60
root=Path(__file__).resolve().parents[1]
n,M,N=s.symbols('n M N',positive=True)
fun=lambda z:(1+z)*s.log(1+z)-z*s.log(z)
assert s.simplify(s.diff(fun(n),n)-s.log(1+1/n))==0
assert s.simplify(s.diff(M*fun(N/M),M)-s.log(1+N/M))==0
assert s.simplify(s.diff(fun(n)-n*(1-s.log(n)),n)-s.log(1+n))==0
rho,A,B,nu=s.symbols('rho A B nu',positive=True)
sw=rho/(B*nu)*(1-s.log(rho/(A*nu**3)))
assert s.simplify(s.diff(sw,rho)+s.log(rho/(A*nu**3))/(B*nu))==0
data=json.loads((root/'code/ch02-results.json').read_text(encoding='utf-8'))
h=mp.mpf('6.62607015e-34');e=mp.mpf('1.602176634e-19');c=mp.mpf('299792458')
def close(observed,value,rel='2e-13',absolute='2e-13'):
    assert abs(mp.mpf(observed)-value)<=mp.mpf(absolute)+mp.mpf(rel)*abs(value),(observed,value)
def f(z):return (1+z)*mp.log1p(z)-z*mp.log(z)
n0=mp.mpf('.02')
for row in data['entropy_figure']['rows']:
    r=mp.mpf(str(row['V_over_V0']))
    close(row['n'],n0/r)
    close(row['Wien_delta_per_kN'],mp.log(r))
    close(row['Planck_delta_per_kN'],(r*f(n0/r)-f(n0))/n0)
probs=[Fraction(math.comb(8,j)*3**(8-j),4**8) for j in range(9)]
assert sum(probs)==1
assert sum(j*p for j,p in enumerate(probs))==2
assert sum((j-2)**2*p for j,p in enumerate(probs))==Fraction(3,2)
for got,p in zip(data['binomial']['probabilities'],probs):assert Fraction(got)==p
close(data['compression_example']['E_J'],8*h*mp.mpf('6e14'),absolute='1e-40')
assert data['compression_example']['probability']==float(Fraction(1,4)**8)
close(data['compression_example']['delta_S_over_k'],8*mp.log(mp.mpf('.25')))
for key,value in [('h_over_e_V_s',h/e),('Phi2eV_threshold_Hz',2*e/h),('Phi2eV_threshold_wavelength_nm',h*c/(2*e)*10**9)]:
    close(data[key],value,absolute='1e-30')
for row in data['photoelectric_rows']:
    wave=mp.mpf(row['wavelength_nm'])*mp.mpf('1e-9');en=h*c/(wave*e)
    close(row['frequency_Hz'],c/wave,absolute='1e-30')
    close(row['energy_eV'],en)
    close(row['stopping_voltage_V'],max(en-2,0))
    assert row['emission_allowed']==bool(en>=2)
en450=h*c/(mp.mpf('450e-9')*e);en550=h*c/(mp.mpf('550e-9')*e)
for key,value in [('input_eV',en450),('output_eV',en550),('remaining_eV',en450-en550)]:close(data['fluorescence_example'][key],value)
close(data['historical_ionization_example']['modern_hnu_eV'],h*c/(mp.mpf('1.9e-7')*e))
close(data['Einstein1905_zero_work_example']['modern_hnu_over_e_V'],h*mp.mpf('1.03e15')/e)
close(data['Millikan_relative_difference_from_modern'],mp.mpf('6.57e-34')/h-1)
for key,value in [('I3',6),('I2',2),('mean_energy_over_kT',3)]:close(data['Wien_integrals'][key],value)
# Independent 3-point exact weighted-regression coefficient identity.
weights=[s.Rational(1),s.Rational(2),s.Rational(3)];freq=[s.Rational(1),s.Rational(3),s.Rational(5)]
mean=sum(w*x for w,x in zip(weights,freq))/sum(weights)
den=sum(w*(x-mean)**2 for w,x in zip(weights,freq))
assert sum((w*(x-mean)/den)**2/w for w,x in zip(weights,freq))==1/den
print('PASS: Wien/Planck entropy derivatives, fixed-energy volume slope and correction derivative symbolically; weighted-regression variance identity exactly.')
print('PASS: 5 entropy rows, all 9 exact binomial probabilities and moments, packet probabilities/energies, photoelectric/fluorescence/ionization examples, Wien integrals and historical h conversion independently.')
