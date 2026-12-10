"""Finish independent C38 shell/current/endpoint and radial wording repairs."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
p=ROOT/"chapters"/"ch38.html";s=p.read_text(encoding="utf-8")
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:80],s.count(a))
 s=s.replace(a,b)
rep(r"It remains the universal kernel with phase",r"Before the remaining integration by parts, also remove any \(q\)-dependent Hölder test factor \(H(p,q)\): write it as \(H(p,p)\chi(p-q)+[H(p,q)-H(p,p)\chi(p-q)]\), where \(\chi\) is a smooth cutoff equal to one near the diagonal. The bracket divided by \(p-q\) is locally \(O(|p-q|^{-1/2})\) and otherwise integrable, so the same near-strip bound and \(L^1\) smooth-approximation oscillation argument removes it. The test remaining in \(q\) is now smooth, and the coefficient \(H(p,p)\) is independent of \(q\). It remains the universal kernel with phase")
rep(r"Indeed its derivative away from \(s\) solves the homogeneous equation;",r"Indeed its columns away from \(s\) solve the homogeneous equation;")
rep(r"Near zero its size is bounded by \(Cr_<^\gamma r_>^{-\gamma}\)",r"Put \(r_<=\min(r,s)\), \(r_>=\max(r,s)\). Near zero its size is bounded by \(Cr_<^\gamma r_>^{-\gamma}\)")
rep(r"The infinite-radius scattering operator does not have a compact resolvent or a complete discrete scattering spectrum.","This compactness statement concerns the fixed-channel bounded-interval regulator; no infinite-radius compact-resolvent claim is used.")
rep(r"Taking the second momentum derivative limit in", "Differentiating in the second momentum argument and then taking the diagonal limit in")
rep(r"gives raw norm \(4E a(p)^2\mathcal L",r"gives raw squared radial norm \(4E a(p)^2\mathcal L")
rep(r"This also makes repulsive suppression transparent for negative \(\eta\).",r"The value at \(\eta=0\) is its removable limit one, by \(1-e^{-2\pi\eta}=2\pi\eta+O(\eta^2)\). This also makes repulsive suppression transparent for negative \(\eta\).")
rep(r"The other solutions have a nonintegrable origin singularity.",r"The independent interior solutions replace \(j_0,j_1\) by \(y_0(x)=-\cos x/x\), \(y_1(x)=-\cos x/x^2-\sin x/x\). Direct differentiation verifies the same radial identities. For \(\kappa=-1\) their \(F\) component has a nonzero \(1/r\) leading term, and for \(\kappa=+1\) their \(G\) component has it; hence these vectors are not radial \(L^2\) at the origin. The displayed \(j\)-vectors are the regular interior choice.")
rep(r"the finite potential step", "the bounded potential kink")
rep(r"The first-order system makes \(G,F\) continuous at \(R\):",r"The potential \(V_R\) is itself continuous at \(R\), with a derivative kink. The first-order system makes \(G,F\) continuous there:")
a=r"For an unpolarized point-sampling allowed source, the neutral massless angular average is proportional to the identity in spinor space."
b=r"For an unpolarized point-sampling allowed source, the neutral massless projector has normalized angular average \(I/2\). Thus \(C(I/2)C^\dagger=(I-\gamma^5)/2\) for our selected chiral \(C\), whereas the vector model gives \(I/2\)."
rep(a,b)
a=r"In the selected chiral model the remaining factor is \(I-\gamma^5\); the parity-paired angular sum has zero \(\gamma^5\) expectation, because \(\gamma^5\) connects opposite-parity upper and lower angular functions and their full angular integral vanishes."
b=r"""After extracting the common factor \(1/2\), the chiral remaining factor is \(I-\gamma^5\). In fact every real radial pair has zero pointwise \(\gamma^5\) bilinear here. In the Dirac representation \(\gamma^5\) exchanges upper and lower two-spinors, so
\[
 \Psi^\dagger\gamma^5\Psi
 =\frac{iGF}{r^2}
 [\Omega_\kappa^\dagger\Omega_{-\kappa}
          -\Omega_{-\kappa}^\dagger\Omega_\kappa]=0.
\]
The equality uses \(\Omega_{-\kappa}=-\boldsymbol\sigma\cdot\hat r\,\Omega_\kappa\) and Hermiticity of \(\boldsymbol\sigma\cdot\hat r\), which make the two bracketed scalar products equal and real. The statement is therefore stronger than just an angular cancellation."""
rep(a,b)
rep(r"Neutral plane-wave variation contributes at most \(qRB_\rho\) times the electron sup norm.",r"For each fixed spin contraction, neutral plane-wave variation contributes at most \(\|C\|qRB_\rho\) times the electron sup norm, since its unit neutral spinor has norm one. In (38.32), \(f\) can instead denote the full amplitude including \(C\); the same operator norm is then already inside its sup bound.")
rep(r"The shell's elementary interior functions, or a specified bounded interior charge profile solved by the same initial-value method, supply the remaining electron variation.",r"The shell's elementary interior functions supply the remaining electron variation in this selected model. A different bounded charge profile still requires a justified origin-regular radial construction and the corresponding variation estimate; its boundedness alone does not license arbitrary singular-endpoint initial data.")
rep(r"For selected neutral masses", "For selected neutral masses") if False else None
rep(r"The terminal endpoint is set by the lightest mass with nonzero weight.",r"Each term in (38.34) uses the same piecewise threshold definition as (38.33), so negative \(\epsilon\) is assigned zero before the square root. The terminal endpoint is set by the lightest accessible mass with nonzero weight.")
# Join one identity into a single readable inline math expression.
rep(r"The exact identity for pair creation is \(A_s^\dagger B_r^\dagger=\) \(c_s^\dagger d_r^\dagger P_e\).",r"The exact identity for pair creation is \(A_s^\dagger B_r^\dagger=c_s^\dagger d_r^\dagger P_e\).")
p.write_text(s,encoding="utf-8")
# The helper's free zero-momentum value is exactly F0=1.
p=ROOT/"code"/"ch38_compute.py";s=p.read_text(encoding="utf-8");s=s.replace("def logF(E,g,R=.02,m=1.):\n p=", "def logF(E,g,R=.02,m=1.):\n if g==0:return 0.\n p=");p.write_text(s,encoding="utf-8")
print("C38 shell/current/endpoint and radial follow-up repairs saved.")
