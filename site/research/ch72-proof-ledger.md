# C72 proof ledger — exact target statements and derivation obligations

Updated 2026-12-09. Author's derivations and assumptions; independent acceptance pending.

## P72.1 — Constitutive laws and sourced field equations

**Status:** exact conditional model consequence. Work on Minkowski space with signature \(+---\), \(c=1\), rationalized Heaviside–Lorentz units and field scale \(b>0\). Define
\[
\Delta=1-\frac{E^2-B^2}{b^2}-\frac{(E\cdot B)^2}{b^4},\qquad
L=b^2(1-\sqrt{\Delta}),
\]
on the real branch \(\Delta>0\). Assume smooth fields and compactly supported variations. Set \(E=-\nabla\phi-\partial_tA,\ B=\nabla\times A\), \(D=\partial L/\partial E,\ \mathsf H=-\partial L/\partial B\). Differentiate \(\Delta\) componentwise to obtain
\[
D=\frac{E+(E\cdot B)B/b^2}{\sqrt\Delta},\qquad
\mathsf H=\frac{B-(E\cdot B)E/b^2}{\sqrt\Delta}.
\]
Use the source density \(L-\rho\phi+j\cdot A\), equivalent to \(-j^\mu A_\mu\) if \(j^\mu=(\rho,j)\), \(A_\mu=(\phi,-A)\), signature \(+---\). Vary \(\phi,A\), integrate by parts, and derive \(\nabla\cdot D=\rho\) and \(\nabla\times\mathsf H-\partial_tD=j\). Derive \(\nabla\cdot B=0,\ \nabla\times E+\partial_tB=0\) from the definitions. State source and boundary conventions at the derivation.

## P72.2 — Weak-field expansion

**Status:** controlled asymptotic expansion. Set \(x=(E^2-B^2)/b^2+(E\cdot B)^2/b^4\), and assume \(|E|,|B|\leq\epsilon b\) for fixed sufficiently small \(\epsilon\) so \(|x|<1\). Taylor's theorem gives \(1-\sqrt{1-x}=x/2+x^2/8+O(x^3)\). Keeping terms through total field degree four,
\[
L=\frac12(E^2-B^2)+
\frac{(E^2-B^2)^2+4(E\cdot B)^2}{8b^2}
+O(F^6/b^4).
\]
Give a local Taylor remainder bound on any fixed compact subdomain \(|x|\leq x_*<1\). Explain \(O(F^6/b^4)\) as total field degree six and above, not one tensor component.

## P72.3 — Hamiltonian density and electric Legendre map

**Status:** exact model consequence on the electric branch. Call energy density \(\mathcal H\) to distinguish it from magnetic intensity \(\mathsf H\). Define \(\mathcal H=D\cdot E-L\). Derive the full expression by algebraic inversion/substitution:
\[
\mathcal H(D,B)=b^2\left(\sqrt{1+\frac{D^2+B^2}{b^2}
+\frac{|D\times B|^2}{b^4}}-1\right).
\]
State where the electric Hessian makes the Legendre map locally invertible. For \(B=0\), show in order
\[
D=\frac{E}{\sqrt{1-E^2/b^2}},\quad
E=\frac{D}{\sqrt{1+D^2/b^2}},\quad
\mathcal H(D,0)=b^2(\sqrt{1+D^2/b^2}-1),\quad
\frac{\partial\mathcal H}{\partial D}=E.
\]

## P72.4 — Distributional point source and bounded electric field

**Status:** exact conditional electrostatic solution. Let \(q\ne0\), impose \(\rho=q\delta_0,\ j=0,\ B=0\), radial symmetry away from the origin, the flux condition \(\lim_{R\downarrow0}\int_{|x|=R}D\cdot dS=q\), and \(D\to0\) at infinity. Away from zero, \(\nabla\cdot D=0\) gives \(r^2D_r=C\); flux fixes \(C=q/(4\pi)\). Verify distributionally by testing against \(\psi\in C_c^\infty(\mathbb R^3)\) that
\[
\nabla\cdot\frac{q\hat r}{4\pi r^2}=q\delta_0.
\]
Invert the \(B=0\) constitutive law. With \(r_0^2=|q|/(4\pi b)\),
\[
E(r)=\operatorname{sgn}(q)\frac{b r_0^2}{\sqrt{r^4+r_0^4}}\hat r.
\]
Check \(E_r\to\operatorname{sgn}(q)b\) as \(r\downarrow0\), while the vector itself has no direction-independent value at the origin; check \(E\sim q\hat r/(4\pi r^2)\) at infinity and \(D\)'s flux equals q. Distinguish bounded \(E\) from a smooth field at the source.

## P72.5 — Finite energy and exact integral

**Status:** exact theorem in this specified model, subject to the point-source boundary condition. Integrate the Hamiltonian over \(\mathbb R^3\):
\[
U=4\pi b^2r_0^3I,\qquad
I=\int_0^\infty(\sqrt{1+x^4}-x^2)\,dx.
\]
Near zero the integrand tends to 1. At infinity rationalize it as \(1/(\sqrt{1+x^4}+x^2)\sim1/(2x^2)\); both ends are integrable. Differentiate explicitly:
\[
\frac{d}{dx}\left[x(\sqrt{1+x^4}-x^2)\right]
=3(\sqrt{1+x^4}-x^2)-\frac2{\sqrt{1+x^4}}.
\]
Show the boundary expression tends to zero at both endpoints. Integration gives \(I=2J/3\), \(J=\int_0^\infty dx/\sqrt{1+x^4}\). Substitute \(t=x^4\):
\(J=\frac14B(1/4,1/4)=\Gamma(1/4)^2/(4\sqrt\pi)\).
Derive the beta/gamma relation from their defining integrals by \(u+v=s,\ u/(u+v)=t\), including Jacobian \(s\); do not leave it as a citation. Thus
\[
I=\frac{\Gamma(1/4)^2}{6\sqrt\pi}=1.23604978486758\ldots,\qquad
U=\frac{\Gamma(1/4)^2}{12\pi}|q|^{3/2}\sqrt b.
\]
Check \([U]=L^{-1}\) in four-dimensional natural units and \(U\to0\) as \(q\to0\). Explicitly state classical finiteness proves no quantum finiteness claim.

## P72.6 — Electrostatic Hessian

**Status:** exact pointwise result, not global minimization. For \(y=D^2/b^2\),
\[
\frac{\partial^2\mathcal H}{\partial D_i\partial D_j}
=(1+y)^{-1/2}\delta_{ij}
-\frac{D_iD_j}{b^2}(1+y)^{-3/2}.
\]
Derive by differentiating \(\partial\mathcal H/\partial D_i=D_i(1+y)^{-1/2}\). Vectors orthogonal to nonzero \(D\) have eigenvalue \((1+y)^{-1/2}\), twice; the parallel direction has eigenvalue \((1+y)^{-3/2}\). At \(D=0\), all eigenvalues are 1. Conclude strict pointwise convexity at finite \(D\); at large \(|D|\), \(\mathcal H(D,0)\sim b|D|\) remains coercive, while the vanishing smallest Hessian eigenvalue rules out a uniform positive Hessian bound or global strong-convexity bound. Do not promote this to existence/uniqueness of a distributional minimizer or full dynamical stability.

## P72.7 — Constant-electric-background quadratic action and characteristics

**Status:** local exact linearization. Take constant \(E_0\hat z,\ B_0=0,\ s=1-E_0^2/b^2>0\). Expand \(\Delta\) and the square root through second order in perturbations, showing intermediate terms. Show that the first variation \(D_0\cdot e\) is a boundary term for compactly supported perturbations, so the background solves the source-free equations. Derive
\[
L_2=\frac12\left(
\frac{|\delta E_\perp|^2}{\sqrt s}
+\frac{\delta E_\parallel^2}{s^{3/2}}
-\frac{|\delta B_\perp|^2}{\sqrt s}
-\sqrt{s}\,\delta B_\parallel^2\right).
\]
Then \(\epsilon=\operatorname{diag}(s^{-1/2},s^{-1/2},s^{-3/2})\), \(\mu^{-1}=\operatorname{diag}(s^{-1/2},s^{-1/2},s^{1/2})\). For source-free Fourier modes with \(e^{i(k\cdot x-\omega t)}\), derive \(B=k\times E/\omega\), \(H=\mu^{-1}B\), \(k\times H=-\omega D\), and \(k\cdot D=0\). Show the constrained matrix problem and solve for \(k\) in the x-z plane, obtaining both physical modes:
\[
\frac{\omega^2}{|k|^2}=\cos^2\varphi+s\sin^2\varphi.
\]
The constraint/gauge direction is not a third propagating mode. For \(s>0\), speeds are real; as \(s\to0\), the transverse speed tends to zero and uniform hyperbolicity fails. The two polarizations coincide, so do not call the system strictly hyperbolic. The calculation is not a global point-source stability theorem.

## P72.8 — Classical program versus quantum and string applications

**Status:** source-bounded historical statement and conceptual distinction. Born's own 1937 text, printed pp. 238–244, describes a canonical operator attempt and unresolved finite-energy/spectral and divergence problems. Later string papers introduce BI/DBI-type effective actions only within stated string approximations and brane settings. Inspect actual original pages before describing a technical mechanism; state perturbative order, background, dimension, derivative/low-energy regime. Never infer that the later action validates a classical BI point electron as a UV-complete quantum field theory.

