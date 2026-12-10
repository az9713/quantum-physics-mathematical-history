from pathlib import Path
import json,hashlib
b=Path(__file__).resolve().parents[1]
p=b/'code/ch27-compute.py';s=p.read_text();s=s.replace('Numerical neutral BVP at R=10000 with','Numerical neutral scaled log-radius BVP at R=100000000 with');p.write_text(s)
p=b/'code/ch27-results.json';d=json.loads(p.read_text());d['figures'][0]['definition']=d['figures'][0]['definition'].replace('Numerical neutral BVP at R=10000 with','Numerical neutral scaled log-radius BVP at R=100000000 with');p.write_text(json.dumps(d,indent=2))
note='''

## Independent-review repairs, actual saved author revision

The independent math review exposed a real tail-conditioning defect in the earlier unscaled BVP. The replacement uses logarithmic radius and order-one y/F and xi*yprime/F, R=10^4,10^6,10^8, tol1e-10. Recomputed Phi(0)=3.91593137 (ordinary estimate, only 3.9159 claimed in text), phase(Cs,300)=4.1688612744, phase(Cs,1000)=4.1688665240. The figure now uses direct quadrature at every displayed angular-count point. The omitted exact tail bound is not a solver error certificate. Outward energy bracket is .764838 to .774520; interval slope certificate remains coarse 1.58<s<1.60.

Author actually re-viewed collected 283 (presentation 8 January1928),285 (.87 at .3),288 (Rasetti),289 (sqrtx Bessel, slope-one inner model, printed n+1),290 (editor Ne1.36 Ar2.20 both below theory),297 (polarizability/resonance omitted), and German552 literal xJ1 (not the same differential solution). German553 prints n-1. No cause or unseen erratum inferred. Nature halfinteger chronology wording corrected. Dirac377–381 are earlier material in same article, not a later contribution.

New source: original German ZPhys26,54–56(1924), Über die Wahrscheinlichkeit der Quantenzustände, DOI10.1007/BF01327311. Local history-review-27-z26.pdf SHA7dfbcdbf6abbcecbd5dab53780d10b1ca5f8fb45e03b0a95eb67a8072b52121d. Author actually viewed title leaf (Ausgegeben August1924) and all54–56, evidence ch27-author-z26-{4,61,62,63}.png. Receipt4June1924; Herzfeld antecedent; Born thanked for mixtureentropy; pairwise excludedvolume b differs from Italian unitvolume 4sum nivi. Equation10 is summation overk, equation11 grounddominance suppression exp(-n1vi/V). These statements do not discharge the separate full internal-state supplement and do not claim electron-ion equilibrium. Conflicting modern December metadata does not override original volume month; no exact day inferred.

Proof repairs cover bounded B_j variations, N=0 multiplier exclusion, min(N/Z,1) normalization, radius Jacobian, first-exit initial certificate, exact spectral form domains and bracketing, determinant (N-2)! combinatorics/H1 Coulomb domain, square-root regularization and weak product/zero-set gradient, translated-fragment cross decay, gas-mode saturation/ties, independent uniform positions and canonical energy assumption, and Wronskian/quadrature/zero-count phase branch. Original slope-one exponential-series recurrence and integrated Wentzel nodal formula are now reconstructed, with formal-series limits explicit. Author self-checks remain distinct from independent acceptance.
'''
with (b/'research/ch27-source-ledger.md').open('a',encoding='utf-8') as f:f.write(note)
with (b/'research/ch27-remaining-obligations.md').open('a',encoding='utf-8') as f:f.write('\n\nReview-repair update: German1924 pp54–56 and exact contrast with Italian internal-state note are now source-crosswalked in §27.20, but complete thermodynamic derivation and later ionization/relativistic application obligations remain open as above. This is not all-corpus acceptance.\n')
(b/'research/ch27-author-repair-map.md').write_text(note,encoding='utf-8')
print(hashlib.sha256((b/'chapters/ch27.html').read_bytes()).hexdigest())
