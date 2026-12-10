# Planck 1915 DPG second communication: equations (28)–(69)

Updated 2026-12-10. This is a bounded source transcription and modern reconstruction of the second DPG communication, not a claim that every line of the 1915 article has been diplomatically transcribed. It separates what the page images show from what follows under explicit modern hypotheses.

## Source record and actual read scope

Max Planck, “Die Quantenhypothese für Molekeln mit mehreren Freiheitsgraden. Zweite Mitteilung (Schluß),” *Verhandlungen der Deutschen Physikalischen Gesellschaft* 17 (1915), no. 24, printed pp. 438–451. The cited scan is the already-documented Harvard-attributed Google Books volume `7MfiAsHbP5IC`, opened in its visible page-image viewer at `https://books.google.com/books?id=7MfiAsHbP5IC&pg=PA438`. I visually read the page images pp.438–451 while advancing in the same volume viewer. Pages 439–442 contain §§9–11 and equations (28)–(38); pp.443–444 contain the entropy, energy, and free-energy equations (39)–(47); pp.445–447 contain the central-force setup and phase-volume equations (48)–(60); pp.448–449 contain the harmonic-central boundaries and figure (61)–(65); pp.450–451 contain the spatial oscillator, partition sum, and limits (66)–(69). The page images were inspected for these claims, but no independent diplomatic transcription or reprint collation is claimed. The scan yields no issue-distribution date; the meeting date is not used as one.

## I. Printed general construction: equations (28)–(47)

### Invariant boundary families (28)–(35)

On p.439 Planck introduces one family of level surfaces \(g=0,g_1,g_2,\ldots\), then further families \(g'=0,g'_1,\ldots\), \(g''=0,g''_1,\ldots\), etc., in (28)–(29). These are supposed to divide phase space into elemental regions. His text on pp.439–442 supplies five selection conditions: (1) each boundary quantity is constant under the unperturbed motion; (2) the boundary has coordinate-independent physical meaning; (3) the cells fill the available state space; (4) a successive restriction of freedoms gives a unique continuation of the construction; and (5) the labels separate the selected freedom-groups. Planck uses “coherent” for freedoms assigned to the same boundary family and “incoherent” for freedoms assigned to different families. The paper does not give a general existence or uniqueness theorem for such boundary functions.

For canonical variables \((\phi_i,\psi_i)\) and energy \(u(\phi,\psi)\), the displayed Hamilton equations (30) are the proportionality of coordinate and impulse increments to the corresponding Hamiltonian derivatives. In modern time notation this is

\[
\dot\phi_i=\frac{\partial u}{\partial\psi_i},\qquad
\dot\psi_i=-\frac{\partial u}{\partial\phi_i}.
\]

Thus a differentiable boundary function \(g_a(\phi,\psi)\) is invariant precisely when

\[
\frac{d g_a}{dt}=\{g_a,u\}=0
\]

along the flow. The second statement is the standard Hamiltonian conservation test; it does not establish that a complete independent family exists. The phase-space argument that follows is valid on regular invariant regions where the selected level sets and coordinates are differentiable and have full rank.

Planck’s equation (31) integrates the canonical phase-volume element over a thin band in the selected boundary labels and over the associated angular variables; the band volume depends on the boundary values and their differentials. Equation (32) states \(i+i'+i''+\cdots=f\), where the integer groups count the \(f\) degrees of freedom assigned to each boundary family. The dimensional count is plausible when the family coordinates are independent and their level sets form a regular local foliation. It is not a proof of global action-angle coordinates, nor does it apply at singular or resonant tori without separate analysis.

Equations (33)–(35) choose and use boundary variables so that the phase-volume factor is written as a product of differentials, \(dG=dg\,dg'\,dg''\cdots\), hence \(G=gg'g''\cdots\) after an origin and normalization are selected; the energy is then treated as a function of the boundary labels. This product is a source model prescription whose validity requires a suitable Jacobian normalization. A local modern comparison is Liouville–Arnold theory: on a regular compact integrable torus in canonical \(T^*Q\), action-angle coordinates obey \(d\Gamma=d^f I\,d^f\theta\); integrating the angles gives \((2\pi)^f d^fI\). If the selected \(g_a\) are independent functions of those actions, the transformed volume is

\[
dG=(2\pi)^f\left|\det\frac{\partial I}{\partial g}\right|d^f g.
\]

A constant determinant can be absorbed by rescaling the \(g_a\), yielding Planck’s differential product locally. A nonconstant determinant cannot be removed by constant rescaling. The 1915 paper’s general factorization therefore needs this additional Jacobian condition; the local theorem does not prove its five boundary conditions for an arbitrary molecule.

### Cell weights and statistical mechanics (36)–(47)

Planck’s equation (36) assigns a phase-volume cell with labels \(n,q,r,\ldots\) the weight

\[
G_{nqr\ldots}=\bigl[(n+1)^{i'}-n^{i'}\bigr]
\bigl[(q+1)^{i''}-q^{i''}\bigr]
\bigl[(r+1)^{i'''}-r^{i'''}\bigr]\cdots h^f,
\]

with the exponents supplied by the numbers of freedoms assigned to the corresponding groups (and with the initial family treated by the paper’s corresponding indexing convention). Equation (37) writes \(G_{nqr\ldots}=pG_{000\ldots}\); (38) gives \(p\) as the product of those integer-power differences. For nonnegative integer labels and positive integer exponents, each difference is an integer by the binomial theorem, so this *prescribed* relative cell multiplicity \(p\) is an integer. It is not a theorem that every invariant partition of a general classical system has equal elemental volumes or these weights.

Modern derivation of the source’s equilibrium formulas: let cells \(a\) have assigned degeneracy \(p_a\in\mathbb N\), representative/mean energy \(\bar u_a\), and occupancy \(N_a\), with \(\sum_aN_a=N\). The multinomial count under Planck’s cell prescription is

\[
\Omega=\frac{N!}{\prod_aN_a!}\prod_a p_a^{N_a}.
\]

For a finite collection of cells, Stirling’s formula at large \(N_a\) gives \(S=k\ln\Omega=-kN\sum_aw_a\ln(w_a/p_a)+o(N)\), \(w_a=N_a/N\); for an infinite set, this same step needs tail/integrability control and cannot be inferred from pointwise Stirling alone. This is the structure of source equation (39); (40) defines \(w_a=N_a/N\), and (41) imposes \(\sum_aw_a=1\). Maximizing this entropy subject to normalization and \(\sum_aw_a\bar u_a=\bar u\) gives, by Lagrange multipliers,

\[
w_a=\frac{p_a e^{-\beta\bar u_a}}{Z},\qquad
Z=\sum_a p_a e^{-\beta\bar u_a},
\]

provided \(Z(\beta)\lt\infty\) and the selected mean energy is feasible. In the canonical ensemble, direct substitution yields

\[
U=N\frac{\sum_a p_a\bar u_a e^{-\beta\bar u_a}}{Z},\qquad
S=N\left(\frac{\bar u}{T}+k\ln Z\right),\qquad
F=-NkT\ln Z,
\]

where \(\beta=(kT)^{-1}\). With Planck’s characteristic function \(\Psi=-F/T\), this gives \(\Psi=Nk\ln Z\). These are the content of (45)–(47), with (42)–(44) supplying the mean energy and substitutions. The identity \(U=-N\partial_\beta\ln Z\) and heat capacity from another derivative follow when differentiation under the sum is justified by convergence in a neighborhood of \(\beta\). The original derivation does not prove the required convergence for every potential or cell spectrum.

## II. Central-force phase volume and harmonic boundaries (48)–(65)

### Canonical central-force variables (48)–(57)

For a point mass \(m\) in a fixed central potential \(f(r)\), Planck uses spherical coordinates \(r,\theta,\phi\), with canonical momenta \(\rho=m\dot r\), \(\eta=mr^2\dot\theta\), and \(\psi=mr^2\sin^2\theta\,\dot\phi\) in (48). His energy and squared total angular momentum are

\[
u=\frac1{2m}\left(\rho^2+\frac{\eta^2}{r^2}+\frac{\psi^2}{r^2\sin^2\theta}\right)+f(r),\qquad
v^2=\eta^2+\frac{\psi^2}{\sin^2\theta},
\]

in (49)–(50); the symbols \(u\) and \(v>0\) denote energy and angular-momentum magnitude. Energy and angular momentum are conserved, so the candidate boundary families are functions of these invariants. Planck introduces the orbital-plane inclination \(\theta'\), its azimuth \(\phi'\), and an in-plane radius angle \(\chi\). His (51)–(55) relate them to the spherical coordinates and momenta:

\[
r'=r,\qquad \cos\theta=\sin\theta'\cos\chi,
\]
\[
\cos(\phi-\phi')=-\frac{\cos\theta'\cos\chi}{\sin\theta},\qquad
\tan(\phi-\phi')=\frac{\tan\chi}{\cos\theta'},
\]
\[
\rho^2=2mu-\frac{v^2}{r^2}-2mf(r),\qquad
\eta=\frac{v\sin\theta'\sin\chi}{\sin\theta},\qquad
\psi=v\cos\theta'.
\]

The angle relations describe a position vector in an orbital plane whose normal has spherical angles \((\theta',\phi')\); (54)–(55) are the corresponding angular-momentum components. Coordinate singularities at \(\sin\theta=0\) and angular-chart seams must be treated by chart changes, but are measure-zero in the regular volume calculation.

To verify the full angular block of the six-dimensional Jacobian, first hold \((\theta,\phi)\) fixed and change \(\eta\) to \(v\), using \(v^2=\eta^2+\psi^2/\sin^2\theta\). This gives \(|\partial\eta/\partial v|=v/|\eta|\). Next, at fixed \(\theta'\), \(\partial\theta/\partial\phi'=0\), \(\partial\phi/\partial\phi'=1\), and differentiating \(\cos\theta=\sin\theta'\cos\chi\) gives \(|\partial\theta/\partial\chi|=|\sin\theta'\sin\chi|/\sin\theta=|\eta|/v\). Since \(\psi=v\cos\theta'\), the wedge Jacobian from \((v,\theta',\phi',\chi)\) to \((\eta,\psi,\theta,\phi)\) therefore has absolute value

\[
\left|\det\frac{\partial(\eta,\psi,\theta,\phi)}{\partial(v,\theta',\phi',\chi)}\right|=v\sin\theta'.
\]

At fixed \(r,v\), equation (53) gives \(du/d\rho=\rho/m\), hence \(d\rho=(m/|\rho|)\,du\) on each radial branch. Multiplying this radial factor by the complete angular Jacobian above gives the full six-dimensional Jacobian in (56)–(57):

\[
D=\left|\det\frac{\partial(\rho,\eta,\psi,\theta,\phi)}{\partial(u,v,\theta',\phi',\chi)}\right|_{r\ \mathrm{fixed}}
=\frac{mv\sin\theta'}{|\rho|}.
\]

Integrating \(D\,du\,dv\,d\theta'\,d\phi'\,dr\,d\chi\), with \(0\le\theta'\le\pi\), \(0\le\phi'\) and \(\chi\lt2\pi\), and \(r_{\min}\le r\le r_{\max}\), yields \(8\pi^2mv\,du\,dv\int dr/|\rho|\) on one radial branch. Equation (53) has both signs of \(\rho\), so the full phase volume doubles:

\[
dG=16\pi^2v\,du\,dv\int_{r_{\min}}^{r_{\max}}\frac{m\,dr}{|\rho|}.
\]

This independently reproduces Planck’s source reduction following (57). The radial integral is the time \(\tau\) for travel from the inner to outer turning point, and \(d(v^2)=2v\,dv\); hence it is equivalent to (58). The derivation assumes a regular bound orbit with two turning points and no collision/circular degeneracy.

### Independent regular-sector derivation of (58)–(60)

Assume a smooth central potential has a regular bound orbit with two simple radial turning points, finite radial period \(T_r\), and \(v>0\). Use standard actions

\[
J_r=\frac1{2\pi}\oint p_r\,dr,\qquad J_\theta=v-|L_z|,\qquad J_\phi=L_z.
\]

The radial action derivative is

\[
\frac{\partial J_r}{\partial u}=\frac1{2\pi}\oint\frac{m\,dr}{p_r}=\frac{T_r}{2\pi},
\]

because \(dt=m\,dr/p_r\) on each radial branch. The transformation from \((v,L_z)\) to \((J_\theta,J_\phi)\) has absolute Jacobian one on each sign half, and \(L_z\in[-v,v]\); integrating over that interval contributes \(2v\,dv=d(v^2)\). Integrating the three action angles over \([0,2\pi)^3\) therefore gives

\[
dG=(2\pi)^3\frac{T_r}{2\pi}\,du\,dv^2
=4\pi^2T_r\,du\,dv^2.
\]

Planck’s \(\tau\) is the travel time from one radial turning point to the other, so \(T_r=2\tau\). This yields his (58),

\[
dG=8\pi^2\tau\,du\,dv^2,
\]

under the regular-sector hypotheses above. The derivation does not cover collision orbits, circular-orbit degeneracies, \(v=0\), separatrices, or global chart/angle singularities; these are measure-boundary questions, not established by the displayed formula.

For the isotropic harmonic potential \(f(r)=m\omega^2r^2/2\), the radial half-period is \(\tau=\pi/(2\omega)\). Substitution into (58) gives

\[
dG=\frac{4\pi^3}{\omega}\,du\,dv^2,
\]

which is (59)–(60), with (59) specifying the potential and (60) the phase-volume density.

### Coherent and incoherent oscillator boundaries (61)–(65)

A bound trajectory in the central isotropic oscillator is an ellipse in a plane. Let its semiaxes be \(a\ge b\ge0\). Its energy and angular momentum are

\[
u=\frac{m\omega^2}{2}(a^2+b^2),\qquad v=m\omega ab.
\]

Define \(u'=u-\omega v\). Then \(u'=\tfrac12m\omega^2(a-b)^2\), so with

\[
g=\frac{\pi u'}{\omega},\qquad g'=4\pi^2v^2,
\]

we have \(g=\tfrac12\pi m\omega(a-b)^2\) and \(g'=4\pi^2m^2\omega^2a^2b^2\). The transformed phase-volume differential is \(dG=dg\,dg'\), consistent with (60). Planck assigns an incoherent one-freedom boundary \(g_n=nh\) and coherent two-freedom boundary \(g'_q=q^2h^2\), as in (61)–(64). Their adjacent boundaries imply

\[
(a-b)^2=\frac{2nh}{\pi m\omega},\qquad
ab=\frac{qh}{2\pi m\omega}.
\]

On p.449 Planck rewrites these in terms of the radii \(c=(a+b)/2\) and \(c'=(a-b)/2\) of the two counter-rotating circular components. They obey

\[
(c')^2=\frac{nh}{2\pi m\omega},\qquad c^2-(c')^2=ab=\frac{qh}{2\pi m\omega}.
\]

The distinct symbol \(c\) is used here to avoid confusing the continuous radius with Planck’s integer cell label \(q\). The relations follow from (61)–(64) and ellipse geometry. Planck’s figure depicts the resulting lattice; this geometry does not establish a quantum spectrum.
## III. Spatial oscillator energy calculation (66)–(69)

For the preceding model, let \(g\in[nh,(n+1)h]\) and \(g'\in[q^2h^2,(q+1)^2h^2]\). Since \(u=\omega g/\pi+\omega\sqrt{g'}/(2\pi)\), the phase-volume-uniform mean is

\[
\bar u_{nq}=\frac{\omega}{2\pi}\left[2\left(n+\frac12\right)h+h\,\frac{q^2+q+1/3}{q+1/2}\right]
=\frac{\omega h}{2\pi}\left(2n+1+\frac{q^2+q+1/3}{q+1/2}\right).
\]

The multiplicity of the \(q\)-cell is its \(g'\)-width divided by \(h^2\): \((q+1)^2-q^2=2q+1\). Consequently the source’s (66)–(67) are recovered from

\[
Z=\sum_{n=0}^\infty\sum_{q=0}^\infty(2q+1)e^{-\beta\bar u_{nq}},\qquad
\Psi=Nk\ln Z.
\]

This computation is a modern derivation of Planck’s continuous cell-average model; it is not a claim that these cell means are exact quantum eigenvalues.

Put \(a=\beta h\omega/(2\pi)\), and define \(F(q)=(q^2+q+1/3)/(q+1/2)\). Polynomial division gives

\[
F(q)=q+\frac12+\frac{1}{12(q+1/2)}.
\]

The partition function factors as \(Z(a)=Z_n(a)Q(a)\), where \(Z_n=e^{-a}/(1-e^{-2a})\) and \(Q(a)=\sum_{q\ge0}(2q+1)e^{-aF(q)}\). To justify the energy limit, set \(x=aq\). Since \(q\lt F(q)\lt q+1\) for \(q\ge1\), the ordinary and first-moment Riemann sums give

\[
a^2Q(a)\longrightarrow\int_0^\infty 2x e^{-x}\,dx=2,\qquad
a^3[-Q'(a)]\longrightarrow\int_0^\infty2x^2e^{-x}\,dx=4.
\]

Indeed, for \(q\ge1\), the scaled summands are bounded by \(a(2x+a)e^{-x}\) and \(a(2x+a)(x+a)e^{-x}\), respectively; these have integrable polynomial-exponential envelopes under the mesh \(a\), while the \(q=0\) contributions vanish in both scalings. Thus \(-a\,\partial_a\ln Q(a)\to2\). The other factor satisfies \(-a\,\partial_a\ln Z_n(a)\to1\). Because \(U/N=-(h\omega/(2\pi))\partial_a\ln Z\) and \(kT=h\omega/(2\pi a)\), these two controlled first-moment limits imply \(U/(NkT)\to3\), Planck’s high-temperature equation (68); this conclusion does not differentiate a partition-function asymptotic without derivative control. The low-temperature ground cell \(n=q=0\) gives

\[
\bar u_{00}=\frac{h\omega}{2\pi}\left(1+\frac{2}{3}\right)=\frac{5h\omega}{6\pi},\qquad
U\longrightarrow N\bar u_{00},
\]

which is equation (69). These limits follow from the source-assigned cell spectrum and multiplicities. The phase-space construction does not independently establish the physical validity of those assignments.

## Open obligations

1. Check the derivation of the boundary-selection conditions and uniqueness statements in §§10–11 against the full surrounding German text; a modern local integrability argument is not a source proof.
2. Obtain an independently accessible reprint only if it is a genuinely distinct source; do not infer missing pages or distribution dates from catalogue records.
3. Keep Planck’s cell-counting postulate distinct from modern quantum eigenstate counting. The entropy derivation assumes assigned integer degeneracies and suitable convergence; it does not derive these from the classical dynamics.
