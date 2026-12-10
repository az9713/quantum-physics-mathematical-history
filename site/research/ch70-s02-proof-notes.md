# C70-S02 proof notes: rank-16 heterotic lattices and currents

Status: held author derivation for independent review. The supplementary HTML preserves its current navigation marker blocks; navigation template reconciliation is coordinated separately. All statements below concern the selected free, chiral, Euclidean 16-boson internal theory; they do not establish the interacting heterotic string.

## A. Classification theorem and scope

Let \(\Lambda\subset E\cong\mathbb R^{16}\) be a full-rank lattice in a positive-definite Euclidean space. Assume it is integral, even, and unimodular: \(x\cdot y\in\mathbb Z\), \(x^2\in2\mathbb Z\), and \(\operatorname{covol}(\Lambda)=1\). The theorem to prove is that, up to Euclidean isometry,
\[
\Lambda\cong E_8\oplus E_8\quad\hbox{or}\quad D_{16}^{+}.
\]
The proof proceeds by an invariant determined by the lattice itself: the coefficient of \(q\) in its theta series counts its norm-two vectors. It is exactly 480. Those vectors form a finite simply-laced root system. A derived ADE graph classification and explicit root counts show that 480 roots in rank at most 16 occur only for root system \(E_8\oplus E_8\) or \(D_{16}\). Their root lattices have determinants 1 and 4, respectively. The first already equals the unimodular lattice; the second has only one even index-two unimodular gluing, up to isometry.

The theorem is purely Euclidean lattice mathematics. The current-algebra consequence uses 16 free chiral bosons with a stated canonical OPE, a momentum-sector Hilbert space \(\bigoplus_{\lambda\in\Lambda}\mathcal F_\lambda\), and the explicitly built cocycle. It does not assert full modular invariance of the heterotic amplitude, a nonperturbative string construction, or interaction/anomaly cancellation.

## B. Theta series: modularity, weight eight, and 480 roots

Use \(q=e^{2\pi i\tau}\), \(\Im\tau>0\), and
\[
\Theta_\Lambda(\tau)=\sum_{x\in\Lambda}q^{x^2/2}.
\]
Positive definiteness gives normal convergence on compact subsets. Evenness makes \(x^2/2\in\mathbb Z\), hence \(\Theta(\tau+1)=\Theta(\tau)\).

For a covolume-one lattice, Poisson summation on the Gaussian gives
\[
\sum_{x\in\Lambda}e^{-\pi t x^2}=t^{-8}\sum_{y\in\Lambda^*}e^{-\pi y^2/t},\qquad t>0.
\]
The Fourier transform used here follows by completing the square in each real coordinate:
\(\widehat{e^{-\pi t|x|^2}}(y)=t^{-8}e^{-\pi|y|^2/t}\). Since integrality gives \(\Lambda\subseteq\Lambda^*\), and covolumes satisfy \(\operatorname{covol}(\Lambda^*)=1/\operatorname{covol}(\Lambda)=1\), the inclusion is equality. Thus \(\Theta(-1/\tau)=(-i\tau)^8\Theta(\tau)\) for imaginary \(\tau=it\), and the Gaussian Fourier transform with complex parameter, holomorphic for \(\Im\tau>0\), extends it to the full upper half-plane. The evenness and self-duality conditions therefore make \(\Theta_\Lambda\) a holomorphic modular form of weight 8 with constant coefficient 1.

Here is the needed weight-8 dimension argument, rather than an imported dimension table. For a nonzero holomorphic modular form \(f\) of weight \(k\) for \(SL_2(\mathbb Z)\), apply the argument principle to \(f'/f\) on the truncated standard fundamental domain
\(\mathcal F_Y=\{|\Re\tau|\le\tfrac12, |\tau|\ge1, \Im\tau\le Y\}\), indenting around zeros on the boundary. The two vertical integrals cancel by \(f(\tau+1)=f(\tau)\). On the two paired halves of the unit-circle boundary, differentiate \(f(-1/\tau)=\tau^k f(\tau)\):
\[
\frac{f'(-1/\tau)}{\tau^2f(-1/\tau)}=\frac{k}{\tau}+\frac{f'(\tau)}{f(\tau)}.
\]
The paired logarithmic-derivative terms cancel; the remaining integral is \(k\int d\tau/\tau\) along the arc from \(\rho\) to \(i\), which subtends angle \(\pi/6\); after division by \(2\pi i\) and using the identified edges, its contribution is \(k/12\). A zero at \(i\) is counted with half weight because it lies on a boundary identified by a stabilizer of order 2; the two identified corners at \(\rho=e^{2\pi i/3}\) are counted with weight 1/3 because the stabilizer has order 3. The top edge tends, from \(f=q^m(a+O(q))\), to the cusp order \(m=\operatorname{ord}_\infty(f)\). The argument principle therefore gives
\[
\operatorname{ord}_\infty(f)+\tfrac12\operatorname{ord}_i(f)+\tfrac13\operatorname{ord}_\rho(f)+\sum_{z\in\mathcal F^\circ}\operatorname{ord}_z(f)=\frac{k}{12}.
\]
For \(k=8\), a cusp form has left side at least 1 while the right side is 2/3, impossible. Thus there are no nonzero weight-8 cusp forms.

To exhibit a normalized weight-8 form, define the absolutely convergent Eisenstein sum
\[
E_4(\tau)=\frac{1}{2\zeta(4)}\sum_{(m,n)\in\mathbb Z^2\setminus\{(0,0)\}}(m\tau+n)^{-4}.
\]
A change of integer basis \((m,n)\mapsto(m,n)\gamma\) proves its weight-4 modular transformation. For \(\Im z>0\), the partial-fraction identity
\[
\sum_{n\in\mathbb Z}(z+n)^{-2}=\pi^2\csc^2(\pi z)=-4\pi^2\sum_{r\ge1}r e^{2\pi i r z}
\]
comes from the poles and residues of \(\pi\cot(\pi z)\), followed by a geometric-series expansion. Differentiating twice and dividing by 6 yields
\[
\sum_n(z+n)^{-4}=\frac{8\pi^4}{3}\sum_{r\ge1}r^3e^{2\pi i r z}.
\]
The elementary Fourier series of \(x^2\) on \([-\pi,\pi]\), Parseval, and \(\int_{-\pi}^{\pi}x^4dx=2\pi^5/5\) give \(\zeta(4)=\pi^4/90\). Separate the \(m=0\) terms in the Eisenstein sum and pair positive/negative \(m\); then
\[
E_4=1+240\sum_{N\ge1}\sigma_3(N)q^N.
\]
Therefore \(E_4^2\) is a weight-8 modular form with constant coefficient 1. Any weight-8 form \(f\) differs from \(f(\infty)E_4^2\) by a cusp form, so the absence just proved shows the space is one-dimensional, generated by \(E_4^2\). Since the coefficient of \(q\) in \(E_4^2\) is \(2\cdot240=480\),
\[
\left|\{x\in\Lambda:x^2=2\}\right|=480.
\]

## C. Deriving the finite ADE root-system list

Let \(R=\{\alpha\in\Lambda:\alpha^2=2\}\). It is finite because a lattice has finitely many points in a compact sphere. If \(\alpha,\beta\in R\), then \(\alpha\cdot\beta\in\mathbb Z\) by integrality, and
\[
s_\alpha(\beta)=\beta-\frac{2(\beta\cdot\alpha)}{\alpha^2}\alpha=\beta-(\beta\cdot\alpha)\alpha\in\Lambda,
\]
with squared norm 2. Thus \(R\) is closed under its root reflections. Its only roots parallel to \(\alpha\) are \(\pm\alpha\), since the fixed norm is 2. It spans a Euclidean subspace of rank \(r\le16\).

Choose \(h\) not orthogonal to any root and call \(R^+=\{\alpha:h\cdot\alpha>0\}\). A positive root not expressible as a sum of two positive roots is simple. Induction on the finite ordered set of positive \(h\)-heights expresses every positive root as a nonnegative integral sum of simple roots. For distinct simple roots \(\alpha,\beta\), Cauchy and integrality give \(\alpha\cdot\beta\in\{-1,0,1\}\). If it were 1, \(s_\alpha\beta=\beta-\alpha\) is a root; either it or its negative is positive, so either \(\beta\) or \(\alpha\) decomposes into two positive roots, contradicting simplicity. Hence distinct simples have inner product 0 or −1.

The simple roots are linearly independent. In a real relation, if all nonzero coefficients have one sign, the corresponding nonzero nonnegative combination \(u\) has \(h\cdot u>0\) because every simple root has positive \(h\)-height, so it cannot vanish. Otherwise split the relation into positive and negative coefficients and write the common vector as \(u=v\), where \(u\) and \(v\) are nonnegative combinations from disjoint sets of simple roots. Their cross inner products are nonpositive, so \(u^2=u\cdot v\le0\). Positive definiteness forces \(u=v=0\), but \(h\cdot u>0\) for any nonzero nonnegative combination; hence both coefficient sets were empty, a contradiction. Thus the simple-root Gram matrix is positive definite, with 2 on its diagonal and 0 or −1 off it.

The graph determines the full root set, not just its simple-root Gram matrix. If \(\beta=\sum_i n_i\alpha_i\) is a positive non-simple root, then
\[
2=\beta^2=\sum_i n_i(\beta\cdot\alpha_i).
\]
At least one index with \(n_i>0\) therefore has \(\beta\cdot\alpha_i>0\). Since \(\beta\ne\alpha_i\), equal lengths, integrality and Cauchy force that inner product to be 1. Reflection gives \(s_i\beta=\beta-\alpha_i\), which is still a positive root and has height \(\sum_jn_j\) smaller by one. Induction shows that every positive root is carried to a simple root by simple reflections; negative roots are their negatives. Thus the entire root set is the union of Weyl orbits generated by the simple-root Gram matrix. Any coordinate model with the same simple-root graph and a reflection-closed spanning set has the same root counts. This is the bridge from the ADE graph calculation to the explicit coordinate counts below.

Make a graph with one node per simple root and an edge for inner product −1. We now constrain the graph by explicit quadratic-form tests.

1. A cycle on \(m\) nodes cannot occur: the vector with value 1 on its cycle and 0 elsewhere has \(x^TCx=2m-2m=0\). Thus every connected component is a tree.
2. A node cannot have four neighbors: on the induced four-leaf star, give the center value 2 and each leaf value 1. Then \(x^TCx=2(4+4)-2(4\cdot2)=0\).
3. Two trivalent nodes cannot occur: take the path between them, give every node on it value 2, and give the two first leaves off each endpoint value 1. If the path has \(d+1\) nodes, its contribution is \(8\); the four leaves contribute \(-8\), so again \(x^TCx=0\).

Consequently each connected graph is a path or a tree with exactly one trivalent node and three arms of positive lengths \(a\le b\le c\). The path is \(A_r\). For the trivalent case, an arm of length \(a\) has Cartan matrix \(C_{A_a}\). Solving \(C_{A_a}x=e_1\) by the recurrence \(2x_i-x_{i-1}-x_{i+1}=0\) gives \(x_1=a/(a+1)\). Taking the Schur complement of the three arms, positive definiteness is exactly
\[
2-\frac{a}{a+1}-\frac{b}{b+1}-\frac{c}{c+1}>0,
\quad\hbox{equivalently}\quad
\frac1{a+1}+\frac1{b+1}+\frac1{c+1}>1.
\]
If \(a+1\ge3\), the left side is at most 1, impossible. Hence \(a=1\). If \(b=1\), any \(c\ge1\) works and the graph is \(D_{c+3}\). If \(b=2\), the inequality becomes \(1/(c+1)>1/6\), giving \(c=2,3,4\), respectively \(E_6,E_7,E_8\). If \(b\ge3\), the sum is at most 1. This derives the finite ADE list without invoking a classification table. Orthogonal graph components give the direct-sum decomposition.

## D. Root counts and the sharp rank-16 bound

For type \(A_r\), the roots \(e_i-e_j\) are generated from the simple roots \(e_i-e_{i+1}\), whose Gram graph is the path; coordinate permutations are their reflections and generate all differences. For type \(D_r\), the roots \(\pm e_i\pm e_j\) are generated by the simple roots \(e_i-e_{i+1}\) (1≤i<r) together with \(e_{r-1}+e_r\); their Gram graph is the one-trivalent \(D_r\) graph. Signed permutations with an even number of sign changes preserve and act transitively on the listed roots. By the height-descent argument, these coordinate models realize the entire root systems attached to those graphs. The classical coordinate root sets are
\[
A_r:\ \{e_i-e_j:i\ne j\}\subset\{x\in\mathbb R^{r+1}:\sum x_i=0\},\qquad
D_r:\ \{\pm e_i\pm e_j:i<j\}\subset\mathbb R^r.
\]
They contain \(r(r+1)\) and \(4\binom r2=2r(r-1)\) roots, respectively. The \(E\)-counts can be obtained explicitly from the following \(E_8\) coordinate set:
\[
R_8=\{\pm e_i\pm e_j:i<j\}\cup
\left\{\tfrac12(\epsilon_1e_1+\cdots+\epsilon_8e_8):\epsilon_i=\pm1,\ \left|\{i:\epsilon_i=-1\}\right|\text{ even}\right\}.
\]
The first part has \(4\binom82=112\) roots; the second has \(2^7=128\), total 240. This is a root system: reflections in integer roots are signed coordinate swaps with an even number of sign flips, preserving both displayed sets. For a half-root \(\alpha=(\epsilon_i/2)\), its dot product with an integer root is 0 or ±1; in the nonzero case reflection produces a half-root whose number of minus signs is even. For two half-roots, if they differ in \(k\) signs, their dot product is \(2-k/2\), with even \(k\). Values ±2 give each other, 0 fixes the root, and ±1 reflect to an integer root with two nonzero entries. This checks closure in all cases. The set spans \(\mathbb R^8\); the integer \(D_8\) roots form a connected subsystem and every half-root has nonzero dot product with some integer root, so it is irreducible. Since among the rank-8 ADE systems only \(E_8\) has 240 roots, this is the \(E_8\) system.

Intersect \(R_8\) with the hyperplane \(x_7+x_8=0\). The integer roots are 60 with both indices in 1,…,6 and 2 roots \(\pm(e_7-e_8)\); the half-roots require opposite signs in positions 7,8 and an odd number of minuses among positions 1,…,6, giving 64. Total: 126 roots in rank 7. The subsystem is irreducible: its integer \(D_6\) roots form a connected rank-6 set, every half-root has nonzero inner product with a root \(e_i\pm e_j\) among the first six, and \(e_7-e_8\) is nonorthogonal to the half-roots. The only connected rank-7 ADE graphs are \(A_7,D_7,E_7\), whose counts 56,84,126 identify type \(E_7\). Intersect further with \(x_6+x_8=0\). There are 40 integer roots supported in positions 1,…,5 and 32 half-roots, since the final three signs are fixed up to a common choice and the first five have the required parity. Total: 72 roots in rank 6. This subsystem is irreducible: the \(D_5\) integer roots span the first five coordinates and each half-root has nonzero inner product with at least one \(e_i\pm e_j\) among them. The only connected rank-6 ADE graphs are \(A_6,D_6,E_6\), whose counts 42,60,72 identify type \(E_6\). The rank assertions follow from the rank-6 and rank-5 classical subsystems plus a root outside their spans.

For the sharp bound, note from these counts that among irreducible components of rank at most 15 and type other than \(E_8\), roots/rank is at most 28, with equality only for \(D_{15}\). If the root system has no \(E_8\) component and total rank is below 16, it therefore has at most \(28\cdot15=420\) roots. At rank 16, a reducible system has every component rank at most 15, hence at most \(28\cdot16=448\) roots. The only irreducible rank-16 systems are \(A_{16}\) and \(D_{16}\), with 272 and 480 roots. If an \(E_8\) component is present, it contributes 240 roots in rank 8; every remaining rank-\(s\) subsystem contributes at most \(30s\), with equality only if it is a rank-8 \(E_8\). Thus a system of rank at most 16 has at most 480 roots, with equality only for \(E_8\oplus E_8\) or \(D_{16}\). Since the theta calculation gives 480, the lattice roots span all of rank 16 and their root lattice is exactly one of these two.

## E. Determinants and the unique D16 even gluing

For \(D_n=\{z\in\mathbb Z^n:\sum_i z_i\text{ even}\}\), the parity map shows index 2 in \(\mathbb Z^n\), so its covolume is 2 and Gram determinant is 4. The simple roots \(e_i-e_{i+1}\) (1≤i<n) and \(e_{n-1}+e_n\) generate it. Put \(v=(1/2,\ldots,1/2)\); \(2v=(1,\ldots,1)\in D_n\) when n is even. For n=8,16, \(v^2=n/4\) is even. Also \(v\cdot d=(\sum d_i)/2\in\mathbb Z\), so
\[
D_n^+=D_n\cup(v+D_n)
\]
is an even integral index-two extension with covolume 1. For n=8 this is the coordinate \(E_8\) lattice: the integer roots \(\pm e_i\pm e_j\) generate \(D_8\) (for example, the simple roots \(e_i-e_{i+1}\) and \(e_7+e_8\) generate it), while \(v\) itself is one of the norm-two half-roots. Therefore the full displayed \(E_8\) root set generates exactly \(D_8^+\), whose covolume and Gram determinant are 1. For n=16 it is one candidate \(D_{16}^+\). The product \(E_8\oplus E_8\) is also even, integral and unimodular.

If the root lattice \(R=E_8\oplus E_8\) lies in \(\Lambda\), their covolumes are both 1, so the inclusion index is 1 and \(R=\Lambda\). If \(R=D_{16}\), its covolume is 2 and \(\Lambda\) has covolume 1, so \([\Lambda:R]=2\). Integrality implies \(R\subseteq\Lambda\subseteq R^*\). Thus \(H=\Lambda/R\) is an order-two subgroup of the discriminant group \(A_R=R^*/R\).

For completeness, overlattices correspond here to isotropic subgroups of the discriminant quadratic form \(q(x+R)=x^2\pmod{2\mathbb Z}\). It is well-defined because replacing x by x+r changes the square by \(2x\cdot r+r^2\in2\mathbb Z\). If L is even and integral, each class in L/R has q=0. Conversely, the preimage of a subgroup on which q vanishes is even; polarization \(q(x+y)-q(x)-q(y)=2x\cdot y\pmod{2\mathbb Z}\) then gives integral pairings. Covolumes give \(\det L=\det R/|H|^2\).

The dual of \(D_{16}\) consists of vectors whose coordinates are either all integers or all half-integers: testing against \(e_i-e_j\) forces equal fractional parts and testing against \(e_{15}+e_{16}\) makes twice that common fraction integral. Modulo \(D_{16}\), this gives exactly four classes: 0, the vector class \(v_0=e_1\), and the two spinor classes \(s=(1/2,\ldots,1/2)\) and \(c=(1/2,\ldots,1/2,-1/2)\). Each nonzero class has order two. Their quadratic values are \(q(v_0)=1\pmod2\) and \(q(s)=q(c)=16/4=4=0\pmod2\). Thus the only order-two isotropic choices are \(\langle s\rangle\) and \(\langle c\rangle\). A reflection of one coordinate preserves \(D_{16}\) and exchanges s and c, so these give one isometry class. The resulting even unimodular lattice is \(D_{16}^+=D_{16}\cup(s+D_{16})\). Its new coset vectors have norm at least 4, so its norm-two roots remain exactly \(D_{16}\). This closes the classification; it does not merely cite that only two such lattices exist.

## F. Free chiral bosons and the physical current algebra

Choose 16 chiral bosons with
\[
X^I(z)X^J(w)\sim-\delta^{IJ}\log(z-w),\qquad
T(z)=-\tfrac12:\partial X^I\partial X^I:.
\]
Then \(\partial X^I(z)\partial X^J(w)\sim-\delta^{IJ}(z-w)^{-2}\), \(H^I=i\partial X^I\) obey \(H^I(z)H^J(w)\sim\delta^{IJ}(z-w)^{-2}\), and the stress tensor has central charge 16. For the lattice Hilbert space \(\mathcal H_\Lambda=\bigoplus_{\lambda\in\Lambda}\mathcal F_\lambda\), the full normal-ordered exponential includes the zero-mode translation: it sends a momentum vacuum \( |\mu\rangle \) to \(z^{\lambda\cdot\mu}|\lambda+\mu\rangle\), in addition to its oscillator factors. Define the cocycle operator as a diagonal phase \(C_\lambda|\mu\rangle=\epsilon(\lambda,\mu)|\mu\rangle\), and order the vertex as \(V_\lambda(z)=:e^{i\lambda\cdot X(z)}:C_\lambda\). Thus \(C_\lambda\) acts first, contributing the phase at the incoming momentum, and the full exponential supplies the unique momentum shift. In particular, \(V_\lambda(z)|\mu\rangle=\epsilon(\lambda,\mu)z^{\lambda\cdot\mu}|\lambda+\mu\rangle\) before oscillator descendants are included.

Let \(b_1,\ldots,b_{16}\) be an integral lattice basis with Gram matrix \(G_{ij}=b_i\cdot b_j\) (symmetric integral with even diagonal); write \(\lambda=\sum m_i b_i\), \(\mu=\sum n_i b_i\), and define
\[
\epsilon(\lambda,\mu)=(-1)^{\sum_{i>j}m_i n_jG_{ij}}.
\]
Bilinearity of the exponent gives the associativity condition
\[
\epsilon(\lambda,\mu)\epsilon(\lambda+\mu,\nu)=\epsilon(\mu,\nu)\epsilon(\lambda,\mu+\nu).
\]
Also
\[
\frac{\epsilon(\lambda,\mu)}{\epsilon(\mu,\lambda)}=(-1)^{\lambda\cdot\mu},
\]
because the diagonal Gram terms are even and subtraction equals addition modulo 2. The oscillator OPE supplies the exchange factor \((-1)^{\lambda\cdot\mu}\) under a half-turn of \(z-w\); the cocycle commutator supplies the same sign, so their product is +1. Thus the full lattice vertices are mutually local. A coboundary rephasing \(\epsilon' = f(\lambda)f(\mu)\epsilon(\lambda,\mu)/f(\lambda+\mu)\) can normalize \(\epsilon(\lambda,-\lambda)=1\): choose phases independently on each pair {λ,−λ}; the choices are consistent because evenness implies \(\epsilon(\lambda,-\lambda)=\epsilon(-\lambda,\lambda)\). This change preserves the two-cocycle and commutator equations. In the normalization used here the opposite-root phase is chosen to be +1; Gross et al., Part I, Eq. (2.59), instead print ε(K,0)=1 and ε(K,−K)=−1. The two are related by the explicitly permitted coboundary rephasing and are not being presented as the same source convention.

The oscillator contraction gives the factor \( (z-w)^{\lambda\cdot\mu}\); the ordered zero modes translate the incoming momentum once, and the diagonal cocycle phases combine by its two-cocycle equation. Together these give \[
V_\lambda(z)V_\mu(w)=\epsilon(\lambda,\mu)(z-w)^{\lambda\cdot\mu}
:e^{i\lambda\cdot X(z)+i\mu\cdot X(w)}:.\]
This fixes the zero-mode convention used in every OPE below. For \(H^I=i\partial X^I\), Wick contraction gives
\[
H^I(z)V_\lambda(w)\sim\frac{\lambda^I V_\lambda(w)}{z-w}.
\]
The conformal weight of \(V_\lambda\) is \(h=\lambda^2/2\). For every root \(\alpha^2=2\), the current \(J_\alpha=V_\alpha\) has weight one. The 16 Cartan currents \(H^I\) also have weight one. Expanding the vertex OPE for opposite roots, using \(\epsilon(\alpha,-\alpha)=1\), gives
\[
J_\alpha(z)J_{-\alpha}(w)\sim\frac1{(z-w)^2}+\frac{\alpha\cdot H(w)}{z-w}.
\]
For distinct roots with \(\alpha\cdot\beta=-1\), \((\alpha+\beta)^2=2\), and
\[
J_\alpha(z)J_\beta(w)\sim\frac{\epsilon(\alpha,\beta)J_{\alpha+\beta}(w)}{z-w}.
\]
All other distinct-root products have no pole: by Cauchy, integral inner products of norm-two roots lie in \{-2,-1,0,1,2\}; −2 is the opposite-root case, and the remaining possibilities give no negative powers. Along with \(H^I H^J\sim\delta^{IJ}/(z-w)^2\), these OPEs produce the affine current modes
\[
[H_m^I,H_n^J]=m\delta^{IJ}\delta_{m+n,0},\quad
[H_m^I,J_n^\alpha]=\alpha^I J_{m+n}^\alpha,
\]
\[
[J_m^\alpha,J_n^\beta]=\begin{cases}
\epsilon(\alpha,\beta)J_{m+n}^{\alpha+\beta},&\alpha+\beta\text{ is a root},\\
\alpha\cdot H_{m+n}+m\delta_{m+n,0},&\beta=-\alpha,\\
0,&\text{otherwise}.
\end{cases}
\]
The central term is level one in the normalization with roots of length squared 2. The Jacobi identities follow from associativity of the lattice-vertex products, itself the cocycle equation plus the associative free-boson OPE. Hence the root systems give the finite Lie algebras \(\mathfrak e_8\oplus\mathfrak e_8\) and \(\mathfrak{so}(32)\); with the 16 Cartan currents each has 496 weight-one currents. In the second case the selected lattice includes one spinor-weight coset but not the vector coset, so its global group is the corresponding \(\operatorname{Spin}(32)/\mathbb Z_2\) quotient, not \(SO(32)\). The root system determines the Lie algebra; the additional weight coset determines this global form.

Under the free heterotic mass-shell/level-matching equations quoted in the original GMR source and in C70, \(N=\widetilde N-1+p^2/2\) and \(\alpha'M^2/2=2N\). For a massless state N=0; positive evenness then leaves either p=0 with \(\widetilde N=1\) (the 16 neutral internal oscillator currents) or p²=2 with \(\widetilde N=0\) (the 480 root currents). This recovers the free-theory massless vector count, not the interacting gauge-field action or full string consistency.

## G. Worked-problem targets

1. Derive the \(q\)-coefficient of \(E_4^2\) from the Eisenstein expansion, and interpret it as a norm-two-vector count.
2. Count the 112 integer and 128 half-integer E8 roots, then count the rank-16 D-type roots and verify the two rank-16 totals.
3. Compute \(D_{16}^*/D_{16}\) and its three nonzero quadratic values; determine which order-two subgroups yield even unimodular overlattices and why they give one isometry class.
4. Starting from the stated free-boson contraction, derive \(h(V_\alpha)=\alpha^2/2\), the Cartan-root OPE, and the opposite-root double/simple poles.
5. Apply the original free heterotic level constraint to enumerate the two massless lattice sectors and explain why their 480+16 states fit the current algebra dimension.

Each exercise is to be followed in the HTML by a full worked solution that expands the algebra and states any positivity, integrality, root-length or mass-shell assumption at the step where it is used.
