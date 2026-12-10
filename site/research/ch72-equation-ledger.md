# C72 equation, notation, and unit ledger

Status: planned conventions; no equation has yet passed independent review.

## Conventions

- Minkowski signature \(+---\); \(c=1\); rationalized Heaviside–Lorentz electromagnetism. Set \(\hbar=1\) only in the quantum discussion.
- \(b>0\) has dimensions of electric field. In four-dimensional natural units, \([b]=L^{-2}\). The electric charge \(q\) is dimensionless; \(r,r_0\) have length; \(E,B,D,\mathsf H\) have field dimensions.
- \(L\) is Lagrangian density. \(D_i=\partial L/\partial E_i\); magnetic intensity \(\mathsf H_i=-\partial L/\partial B_i\). Use \(\mathcal H\) for Hamiltonian density.
- Define \(E=-\nabla\phi-\partial_tA\), \(B=\nabla\times A\). The chapter will derive source signs from \(L-\rho\phi+j\cdot A\), not inherit other chapter conventions.
- \(\Delta>0\) is the real square-root branch; a purely electric uniform field obeys \(|E|<b\). Weak field means \(|E|/b,|B|/b\ll1\).

## Central relations

\[
\Delta=1-\frac{E^2-B^2}{b^2}-\frac{(E\cdot B)^2}{b^4},\qquad L=b^2(1-\sqrt\Delta).
\]
\[
D=\frac{E+(E\cdot B)B/b^2}{\sqrt\Delta},\qquad
\mathsf H=\frac{B-(E\cdot B)E/b^2}{\sqrt\Delta}.
\]
\[
\mathcal H(D,B)=b^2\left[\sqrt{1+\frac{D^2+B^2}{b^2}+\frac{|D\times B|^2}{b^4}}-1\right].
\]
\[
\nabla\cdot D=q\delta_0\implies D=\frac{q}{4\pi r^2}\hat r,\qquad
r_0^2=\frac{|q|}{4\pi b},\quad
E=\operatorname{sgn}(q)\frac{b r_0^2}{\sqrt{r^4+r_0^4}}\hat r.
\]
\[
U=4\pi b^2r_0^3\frac{\Gamma(1/4)^2}{6\sqrt\pi}
=\frac{\Gamma(1/4)^2}{12\pi}|q|^{3/2}\sqrt b.
\]
\[
s=1-E_0^2/b^2>0,\quad
\epsilon=\operatorname{diag}(s^{-1/2},s^{-1/2},s^{-3/2}),\quad
\mu^{-1}=\operatorname{diag}(s^{-1/2},s^{-1/2},s^{1/2}),\quad
v^2=\cos^2\varphi+s\sin^2\varphi.
\]

The energy formula has dimension \(L^{-1}\): \(b^2r_0^3\sim L^{-1}\), and \(|q|^{3/2}\sqrt b\sim L^{-1}\). These formulas use HL normalization; SI and Gaussian conversion factors must not be silently mixed in.

The energy integral is
\[
I=\int_0^\infty(\sqrt{1+x^4}-x^2)\,dx.
\]
It converges because the integrand tends to \(1\) at zero and, by rationalization, is asymptotic to \(1/(2x^2)\) at infinity. The identity
\[
\frac{d}{dx}\{x(\sqrt{1+x^4}-x^2)\}
=3(\sqrt{1+x^4}-x^2)-\frac2{\sqrt{1+x^4}}
\]
has a boundary term vanishing at both endpoints. Thus \(I=2J/3\), where \(J=\int_0^\infty dx/\sqrt{1+x^4}\). With \(t=x^4\), \(J=\frac14B(1/4,1/4)=\Gamma(1/4)^2/(4\sqrt\pi)\), and
\(I=\Gamma(1/4)^2/(6\sqrt\pi)=1.23604978486758\ldots\).

