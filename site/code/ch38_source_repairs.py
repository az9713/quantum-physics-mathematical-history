"""Source corrections from independent actual-image inspection; C38 only."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
p=ROOT/"chapters"/"ch38.html";s=p.read_text(encoding="utf-8")
i=s.index("<p>They also avoided assuming an absolute Ra E activity")
j=s.index("<p>The original result was not",i)
s=s[:i]+r"""<p>They also avoided assuming an absolute Ra E activity independently known to arbitrary accuracy. The source was deposited by electrolysis, p. 115; its main p. 117 reduction follows an initial Ra E population \(N_0\), initially without polonium, rather than a continuously fed Ra D source. Ra D contamination was a separate residual-activity correction on p. 119. With the then adopted Ra E and polonium half-periods five and 139 days, and the adopted polonium alpha energy \(5.22\) million electron volts, their growing alpha activity provides an independent normalization. To derive the corresponding two-member chain, set
\[
 \dot N_E=-\lambda_EN_E,\quad
 \dot N_P=\lambda_EN_E-\lambda_PN_P,\quad
 N_E(0)=N_0,\quad N_P(0)=0.
\]
The first equation gives \(N_E=N_0e^{-\lambda_Et}\). Multiplying the second by \(e^{\lambda_Pt}\) and integrating gives
\[
 A_E(t)=N_0\lambda_Ee^{-\lambda_Et},\qquad
 A_P(t)=\frac{N_0\lambda_E\lambda_P}
                 {\lambda_E-\lambda_P}
            (e^{-\lambda_Pt}-e^{-\lambda_Et}).
 \tag{38.37}
\]
At equal rates \(\lambda_E=\lambda_P=\lambda\), the integral directly gives \(A_P=N_0\lambda^2t e^{-\lambda t}\), the continuous limit of this expression. The heat model is \(P(t)=A_E(t)\bar E_\beta+A_P(t)E_\alpha\), after specified contamination, escaping-radiation and instrumental corrections. A measured \(A_P(t_0)\) determines \(N_0\) by dividing it by the known coefficient in (38.37); subtracting its alpha heating and dividing by \(A_E(t)\) then determines \(\bar E_\beta\). This explicitly derives why the activity scale can be removed. A source with continuing parent feed has different equations and is not silently substituted for the historical main calculation.</p>
"""+s[j:]
s=s.replace("The two-page copy includes a footnote about the statistics assumption and its relation to recent work by Heitler and Herzberg.","The two-page copy's footnote states the exclusion/Fermi-statistics assumption and the associated half-integer spin for odd particle totals, contrasted with Bose statistics and integer spin for even totals.")
s=s.replace("the statistics assigned to nitrogen-14 and lithium-6 nuclei","the statistics assigned to nitrogen nuclei (identified in this historical context with nitrogen-14) and lithium-6 nuclei")
s=s.replace("Their mass was conjectural and much smaller than a proton's.","Their mass was conjectured to be of the order of the electron mass and in any event no greater than 0.01 proton mass.")
s=s.replace("It concludes a continuum with superimposed weaker lines, rather than treating the photographic blackening as a direct particle count.","It identifies four resolved maxima on p. 387 and concludes on p. 391 a continuum with superimposed generally weak lines, with stronger lines in the slow-particle region, rather than treating photographic blackening as a direct particle count.")
needle="<p>The 1933 announcement explicitly credits Pauli's neutral-particle hypothesis"
assert s.count(needle)==1
perrin=r"""<p>A contemporary contribution also prevents an exclusive priority story about the creation idea. Francis Perrin's note, presented by Jean Perrin at the 18 December 1933 session of the Académie des Sciences, is a sole-authored note by Francis, not a jointly authored paper. It proposes zero intrinsic neutral-particle mass and, conditional on that hypothesis, explicitly says on p. 1627 that the particle need not pre-exist in the nucleus but may be created like a photon, assigning spin one half. Its footnote also credits Pauli with contemplating zero mass. Perrin's p. 1625 description of Pauli's proposed mass is his paraphrase and does not override the actual circular's broader estimate. <a href="#ref-perrin">[Pe33]</a></p>
<p>Perrin's quantitative argument is not Fermi's phase-space derivation. He conjectures equal emitted momenta to estimate a characteristic electron kinetic energy, and explicitly distinguishes a distribution's mode, which changes with its plotting variable, from its mean. In a static daughter approximation, put total released kinetic energy \(Q\), electron kinetic energy \(T\), and neutral kinetic energy \(Q-T\). Equality of their momentum magnitudes implies \(T^2+2mT=(Q-T)^2+2\mu(Q-T)\). Cancelling \(T^2\) and solving gives
\[
 T_{\rm equal\ momentum}
 =\frac{Q^2+2\mu Q}{2(Q+m+\mu)} .
 \tag{38.38}
\]
At \(\mu=0\) this is \(Q^2/[2(Q+m)]\), the source's expression with factors of \(c\) restored. It is a kinematic consequence of the conjectured equal-momentum event, not a theorem identifying the mean of a continuum weighted by a weak matrix element. Fermi's occupation Hamiltonian and transition-probability calculation give additional theoretical content; the shared photon-creation analogy was not uniquely his unqualified priority.</p>
"""
s=s.replace(needle,perrin+needle)
p.write_text(s,encoding="utf-8")
print("C38 historical source corrections and Perrin comparison saved.")
