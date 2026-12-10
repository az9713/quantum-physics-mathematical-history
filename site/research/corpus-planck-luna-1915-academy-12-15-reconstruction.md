# Planck’s 1915 Academy note: reconstructing equations (12)–(16)

This note reconstructs the central-force phase boundaries that Planck uses in “Bemerkung über die Emission von Spektrallinien,” *Sitzungsberichte der Königlich Preussischen Akademie der Wissenschaften zu Berlin* (1915), pp. 909–913. It distinguishes source equations from the modern action and phase-volume calculations used to verify their factors.

## Inspected original pages and notation

The original page images were inspected in the visible Google Books viewer for the separate Cornell-attributed 1915 Academy volume, ID `n0g8AQAAMAAJ`, at `https://books.google.com/books?id=n0g8AQAAMAAJ&pg=PA909`. The relevant image reads were p. 909, equation (4); p. 910, the Coulomb Hamiltonian and angular momentum in (5)–(6); p. 911, the definitions and phase-volume equations (8)–(15); and p. 912, the relabeling (16). The source says `g_n=nh` and `g'_q=(qh)^2` in (4), with nonnegative integer indices. On p. 911 it sets

\[
\gamma=\frac1c-\frac{\mu c'}{\kappa}>0,
\tag{A1}
\]

The same page gives `g = 2 pi kappa gamma = 2 pi (kappa/c - mu c')` and `g' = 4 pi^2 mu^2 c'^2`, followed by the boundary-label equations:

\[
\frac{\kappa}{c}-\mu c'=\frac{nh}{2\pi},\qquad
\mu c'=\frac{qh}{2\pi}.
\tag{A2}
\]

Here `kappa` denotes the positive Coulomb coupling printed as E_e, `mu` is the reduced mass, `c` is the positive speed parameter determined by the negative binding energy, and `c'` is specific angular momentum; total angular momentum is `L = mu c' > 0`. Equation (16) on p. 912 defines `q' = n + q`, so `q' >= q`; it does not state the strict inequality `q' > q > 0`.

## Radial boundary `g`: the Coulomb radial action

For the relative Coulomb problem, write

\[
H=\frac{p_r^2}{2\mu}+\frac{L^2}{2\mu r^2}-\frac{\kappa}{r}
=-\frac{\mu c^2}{2},\qquad
a=\frac{\kappa}{\mu c^2},\qquad L=\mu c'.
\tag{A3}
\]

For the radial-action derivation take a regular noncollision ellipse with two distinct radial turning points, so `0 < e < 1`; its semilatus rectum is `a(1-e^2)`, hence:

\[
L^2=\mu\kappa a(1-e^2),\qquad
\sqrt{\mu\kappa a}=\frac{\kappa}{c},\qquad
\sqrt{1-e^2}=\frac{\mu c'c}{\kappa}.
\tag{A4}
\]

Let `u` be eccentric anomaly. The Kepler orbit and time law are `r=a(1-e cos u)` and `dt/du=(1-e cos u)/n_K`, where `n_K=sqrt(kappa/(mu a^3))`. Thus:

\[
\dot r=\frac{a e n_K\sin u}{1-e\cos u},\qquad dr=a e\sin u\,du,
\]

and the radial action is

\[
J_r=\frac1{2\pi}\oint p_r\,dr
=\frac{\sqrt{\mu\kappa a}}{2\pi}
\int_0^{2\pi}\frac{e^2\sin^2u}{1-e\cos u}\,du.
\tag{A5}
\]

The integrand identity

\[
\frac{e^2\sin^2u}{1-e\cos u}
=1+e\cos u-\frac{1-e^2}{1-e\cos u}
\]

The elementary integral `integral_0^(2 pi) du/(1-e cos u) = 2 pi/sqrt(1-e^2)` then gives:

\[
\int_0^{2\pi}\frac{e^2\sin^2u}{1-e\cos u}\,du
=2\pi(1-\sqrt{1-e^2}),\qquad
J_r=\frac{\kappa}{c}-L.
\tag{A6}
\]

Planck's radial phase boundary is `g = 2 pi J_r`. Equations (A4)-(A6) therefore recover source equation (12):

\[
g=2\pi\left(\frac{\kappa}{c}-\mu c'\right)
=2\pi\kappa\left(\frac1c-\frac{\mu c'}{\kappa}\right)
=2\pi\kappa\gamma.
\tag{A7}
\]

This derivation uses `0<e<1`, so the radial cycle has distinct turning points. Its continuous limit as `e\to0` has `J_r=0` and is the circular boundary (`n=0`); that degenerate orbit is not treated as a nondegenerate radial cycle. The radial-collision case `L=0` corresponds to `q=0` and is singular, so it is excluded. The label corner `q=q'=0` is also excluded: it cannot represent a finite positive `c` under the radial boundary rule. In particular, the ratio defining `e^2` is used only for `q'>0`.

## Angular boundary `g'`: phase volume on `T^*S^2`

For orientation angles `(theta, phi)`, angular momentum obeys:

\[
L^2=p_\theta^2+\frac{p_\phi^2}{\sin^2\theta}.
\]

At fixed orientation set `P_1=p_theta` and `P_2=p_phi/sin(theta)`. Then `dp_theta dp_phi = sin(theta) dP_1 dP_2`; momenta of magnitude at most `L` form a disk of area `pi L^2`. Integrating over the sphere gives:

\[
\Gamma_{\rm ang}(L)
=\int_0^{2\pi}\!d\phi\int_0^\pi\!\sin\theta\,d\theta\,\pi L^2
=4\pi^2L^2.
\tag{A8}
\]

Consequently the angular boundary is `g' = Gamma_ang(L) = 4 pi^2 L^2 = 4 pi^2 mu^2 c'^2`, which is Planck's equation (13). It is a cumulative phase volume for the two angular freedoms, not the radial action.

## Apply Planck’s cell rule and reconcile the labels

Substitution of `g_n=n h` and `g'_q=(q h)^2` from equation (4) into (A7)-(A8) yields equations (14)-(15). The source allows `n,q\in\mathbb N_0`; the regular noncollision ellipse sector has `q>0` and `q'=n+q>0`:

\[
\frac{\kappa}{c}-\mu c'=\frac{nh}{2\pi},\qquad
\mu c'=\frac{qh}{2\pi},\qquad n,q\in\mathbb N_0.
\tag{A9}
\]

Adding these equations gives `kappa/c=(n+q)h/(2 pi)`. Thus `q'=n+q` and the source's printed relation is `q'\ge q`. For regular noncollision ellipses `q>0`; a nonzero radial-emission line also requires `n>0`, hence `q'>q`. The `n=0` circular boundary is recovered continuously and has zero radial kinetic energy. The paper's labels themselves are nonnegative; `q=0` is the singular radial-collision boundary, and the separate corner `q=q'=0` cannot represent a finite bound orbit.

With this label correction, the eccentricity is:

\[
e^2=1-\frac{q^2}{q'^2},\qquad q'=q+n.
\tag{A10}
\]

Planck then adds a separate physical hypothesis in equations (20)-(21): emitted energy `h nu` equals the maximum radial kinetic energy on the ellipse. The frequency rule does not follow from the classical action calculation or equations (4), (12)-(16). This note reconstructs the phase boundaries and their normalization; it does not derive the emission mechanism, justify the cell postulate from classical dynamics, or establish observed transition probabilities.

## Scope and unresolved source work

The inspected pages support this equation mapping, but this is not a diplomatic transcription of all five pages or an independent proof of Planck's general phase-space construction. The boundary rule remains an added postulate. The connection to Bohr's stationary orbits and the physical status of the emission mechanism need separate historical treatment. The `q=0` radial-collision limit is excluded from this regular derivation and requires singular-limit analysis.
