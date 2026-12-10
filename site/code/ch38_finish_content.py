"""Insert computed figures and exact experimental bridge in the C38 manuscript."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
p=ROOT/"chapters"/"ch38.html";s=p.read_text(encoding="utf-8")
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:80],s.count(a))
 s=s.replace(a,b)
rep("their growing alpha activity provides an independent normalization.", "their separated beta and growing alpha heating contributions allow the unknown source strength to cancel.")
a=r"A measured \(A_P(t_0)\) determines \(N_0\) by dividing it by the known coefficient in (38.37); subtracting its alpha heating and dividing by \(A_E(t)\) then determines \(\bar E_\beta\). This explicitly derives why the activity scale can be removed."
b=r"""In the original heat-ratio reduction, write \(P_{\rm RaE}=A_E\bar E_\beta\), \(P_{\rm Po}=A_PE_\alpha\). Dividing their two expressions eliminates \(N_0\) directly and yields
\[
 \frac{E_\alpha}{\bar E_\beta}
 =\frac{(\lambda_E-\lambda_P)P_{\rm Po}(t)}
 {\lambda_P\,\operatorname{expm1}[(\lambda_E-\lambda_P)t]\,
             P_{\rm RaE}(t)} .
\]
Here \(\operatorname{expm1}(x)=e^x-1\), and at equal rates the expression becomes \(P_{\rm Po}/[\lambda t P_{\rm RaE}]\) by its limit. With the adopted half-periods and the Table I row \(t=2.25\) days, \(P_{\rm Po}=3.68\), \(P_{\rm RaE}=18.3\) in its common heating scale, the calculated ratio is 15.3629, agreeing with the printed 15.4. Dividing the adopted \(5.22\) MeV alpha energy by 15.4 gives about 339,000 eV for that row. This is the historical inference bridge. An independent hypothetical alpha-activity measurement can instead determine \(N_0\), as worked explicitly in Problem 38.6; it is not substituted for the original heat-ratio method."""
rep(a,b)
rep('10.1103/PhysRev.109.1860"', '10.1103/PhysRev.109.1860.2"')
rep('doi:10.1103/PhysRev.109.1860</a>','doi:10.1103/PhysRev.109.1860.2</a>')
figures=[
('<h2 id="spin-sums">',r"""<figure id="time-figure"><img src="../figures/ch38-time.svg" alt="Exact resonant finite-pair probability compared with its perturbative quadratic weight, and the normalized Gaussian-tested sinc kernel approaching its continuum limit"><figcaption>Finite dynamics and the rate kernel answer different questions. Left: \(\lambda|g|=0.2\) in a common energy unit; exact \(\sin^2(0.2t)\) and first-order \(0.04t^2\), plotted through \(t=10\) with the full perturbative weight visible above one. Right: the exact Gaussian-tested integral in Problem 38.3 divided by \(2\pi\), on a logarithmic time axis. Neither curve establishes an exact exponential decay law.</figcaption></figure>
"""),
('<h2 id="endpoint">',r"""<figure id="spectrum-figure"><img src="../figures/ch38-spectrum.svg" alt="Unit-area allowed beta shapes for free and attractive Coulomb cases and three explicit point-density factors on a logarithmic vertical scale"><figcaption>Declared leading allowed chiral model, \(m=1,E_0=4,R=0.02\). Left: free massless neutral particle, point-Coulomb \(g=0.25\) with neutral masses zero and 0.3; each curve has unit area, so this compares shapes. Their unnormalized weights at common \(C_0=1\) are respectively \(25.30133715,77.99465940,75.63033661\). Right: the defined leading complete-two-channel factor \(F_0\) at \(g=0.1,0.3,0.6\), logarithmic vertical scale. These are point-density prescriptions, with the radius error and charge-profile distinctions stated in §§38.8–38.9; no nuclear data were fitted.</figcaption></figure>
"""),
('<h2 id="original">',r"""<figure id="endpoint-figure"><img src="../figures/ch38-endpoint.svg" alt="Kurie endpoint curves for three prescribed neutral masses and a separate massless two-branch excitation example"><figcaption>Ideal static endpoint comparisons with \(m=1,E_0=4\). Left: neutral masses \(0,0.2,0.35\) in the same mass unit. Right: one massless branch versus a specified 70/30 massless branch mixture whose second daughter has excitation \(0.35\). The ordinate divides out the declared common current, Coulomb and nuclear coefficient. Unknown normalization or response would be extra inference parameters. The branch example is not a claim that its exact curve is identical to a massive-neutral curve.</figcaption></figure>
"""),
('<p>The nuclear selection argument also has a precise scope.',r"""<figure id="original-shape-figure"><img src="../figures/ch38-original-shape.svg" alt="Fermi's 1934 polynomial Coulomb-shape approximation compared with its gamma-function expression and the relative numerical error"><figcaption>Recomputation of the German p. 172 approximation at charge strength \(g_{\rm C}=0.6\), \(\gamma=0.8\). Left: \(x^{1.6}e^{\pi\eta}|\Gamma(0.8+i\eta)|^2\), \(\eta=0.6\sqrt{1+x^2}/x\), and the source approximation \(4.5x+1.6x^2\). Right: its relative error on the same \(650\)-point grid \(0.03\le x\le10\), ranging from approximately \(-1.68\) to \(16.27\) percent. The lifetime integral of the subsequent rounded \(x+0.355x^2\) shape is separately evaluated in (38.36). This is an original-formula comparison, not reproduced archival artwork or an experimental fit.</figcaption></figure>
""")]
for anchor,fig in figures:
 assert s.count(anchor)==1
 s=s.replace(anchor,fig+anchor)
p.write_text(s,encoding="utf-8")
print("C38 four figures and original heat-ratio bridge inserted.")
