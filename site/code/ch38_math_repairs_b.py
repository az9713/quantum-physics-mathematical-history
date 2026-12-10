"""Complete C38 origin, gamma, boundary kernel and continuum-measure repairs."""
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
p=ROOT/"chapters"/"ch38.html";s=p.read_text(encoding="utf-8")
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:90],s.count(a))
 s=s.replace(a,b)
a=r"The indicial roots in (38.17) are \(\pm\gamma\). The other local solution behaves as \(r^{-\gamma}\) and is not radial square integrable for \(\gamma\gt1/2\). Consequently the regular solution is unique up to a scalar."
b=r"""The two origin solutions, including their use at nonreal energy, can be constructed directly. Write \(y=(G,F)^T\) and \(y'=(A_\kappa/r+B_z)y\), where
\[
 A_\kappa=\begin{pmatrix}-\kappa&g\\-g&\kappa\end{pmatrix},\qquad
 B_z=\begin{pmatrix}0&z+m\\m-z&0\end{pmatrix}.
\]
The eigenvalues of \(A_\kappa\) are \(\pm\gamma\). In the selected charge range \(2|\kappa|-1\lt2\gamma\lt2|\kappa|\), so their difference is not an integer. For either exponent \(\sigma=\pm\gamma\), choose its eigenvector \(y_0\) and solve
\[
 [(n+\sigma)I-A_\kappa]y_n=B_z y_{n-1},\quad n\ge1,\qquad
 y_\sigma(r,z)=r^\sigma\sum_{n\ge0}y_n(z)r^n.
\]
Every displayed inverse exists; for large \(n\) its norm is \(O(1/n)\). Increasing a fixed constant to cover the finitely many remaining \(n\), induction bounds the coefficients by \(C^n\|B_z\|^n\|y_0\|/n!\). The series and its differentiated series converge locally uniformly in \(r,z\); the coefficients are polynomials in \(z\), so this also gives smooth dependence on real energy. Their fundamental determinant is constant, because the system matrix has zero trace, and is nonzero from the two independent leading eigenvectors. This constructs a full basis with powers \(r^\gamma,r^{-\gamma}\), rather than inferring a second solution just from an indicial equation. Only the regular branch is radial square integrable when \(\gamma\gt1/2\), proving its uniqueness up to a scalar."""
rep(a,b)
needle="This proves the stated integral without assuming an asymptotic table.</p>"
extra=r"""This proves the stated integral without assuming an asymptotic table.</p>
<p>The gamma factors used to normalize the solution are nonzero in this half-plane. To prove it, integrate the beta integral repeatedly by parts to get \(B(z,n+1)=n!/[z(z+1)\cdots(z+n)]\), \(\Re z\gt0\). Changing \(t=u/n\) and using \((1-u/n)^n\le e^{-u}\) on \(0\le u\le n\) gives
\[
 \Gamma(z)=\lim_{n\to\infty}
 \frac{n!\,n^z}{z(z+1)\cdots(z+n)}.
\]
Dominated convergence applies to \(u^{\Re z-1}e^{-u}\). This limit cannot be zero: after finitely many nonzero factors, its logarithm is \(-\log z+z\log n-\sum_{j=1}^n\log(1+z/j)\). The difference \(\log(1+z/j)-z/j\) is \(O(j^{-2})\), locally uniformly in \(z\), and \(\sum_{j=1}^n1/j-\log n\) has a finite limit by integral comparison. Thus the logarithm converges to a finite value and its exponential is nonzero. All gamma arguments in (38.19)–(38.24) have positive real part. This also permits a smooth local phase choice without division by a zero gamma factor.</p>"""
rep(needle,extra)
a=r"The Abel-regularized integral \(\int_0^\infty e^{-iR_*t}t^{a-1}dt=\Gamma(a)e^{-i\pi a/2}R_*^{-a}\) follows first by the Laplace integral at positive damping, then by a limiting integration by parts away from zero. The cutoff replacement has a smooth tail; repeated integration by parts makes it arbitrarily small."
b=r"""The Abel-regularized integral \(\int_0^\infty e^{-iR_*t}t^{a-1}dt=\Gamma(a)e^{-i\pi a/2}R_*^{-a}\) follows from the damped Laplace integral. For a complex frequency \(w\) with \(\Re w\gt0\), \(\int_0^\infty e^{-wt}t^{a-1}dt=\Gamma(a)w^{-a}\): substitution proves it for real positive \(w\), and both sides are holomorphic on the right half-plane by dominated differentiation on compact sets, so the identity theorem proves it there. Now let \(w=\varepsilon+iR_*\) approach the imaginary axis. The pure-power cutoff tail is not initially \(L^1\). For a cutoff \(\chi=1\) near zero, integrate the damped tail with amplitude \((1-\chi)t^{a-1}\) by parts \(N\gt\Re a\) times. Its \(N\)-th derivative is integrable at infinity and vanishes near zero; its integral against \(e^{-wt}\) has a bound independent of \(\varepsilon\ge0\). The boundary terms vanish for positive damping, and the \(L^1\) derivative permits the zero-damping limit. The result is \(O(R_*^{-N})\). This justifies the cutoff replacement and the Abel limit without assigning a nonexistent absolute integral to the undamped pure-power tail."""
rep(a,b)
start=s.index('<h3 id="radial-measure">')
end=s.index('<h3 id="fermi-factor">',start)
s=s[:start]+r"""
<h3 id="radial-measure">The measure is \(dp\): boundary counting and a delta identity</h3>
<p>All statements in the next argument are local in momentum: \(p\) lies in a fixed compact interval \(I\subset(0,\infty)\). The explicit endpoint estimates above concern \(\kappa=\pm1\), which are the channels needed for the factor. More generally the following normalization argument applies to any real regular radial solution with the stated exterior Coulomb field and the origin behavior just constructed, including the finite-charge shell of §38.9.</p>
<p><strong>A uniform exterior estimate.</strong> No unproved differentiability of a scattering phase is needed. From (38.16), put \(\chi=pr+\eta\log(2pr)\), \(z=(e^{-i\chi}u,e^{i\chi}v)^T\). Its equation is \(z'=Kz\), with off-diagonal entries \(c_\kappa e^{-2i\chi}/r,\bar c_\kappa e^{2i\chi}/r\). Integrating \(e^{2i\chi}/r=[2i(pr+\eta)]^{-1}(e^{2i\chi})'\) by parts gives a tail bound \(3/(pr)\) once \(r\ge2|\eta|/p\). Thus \(B=-\int_r^\infty K\) obeys \(\|B\|\le3|c_\kappa|/(pr)\), uniformly on \(I\). Where this is at most one half, \(z=(I+B)w\) gives \(w'=(I+B)^{-1}KBw\), of norm at most \(6|c_\kappa|^2/(pr^2)\). Forward and backward integral iteration bound its transfer matrix and inverse by \(\exp\int\| (I+B)^{-1}KB\|\). Both are uniformly bounded. The limit is \(z_\infty=(D,\bar D)\), with error \(O(1/r)\); a zero terminal vector would force the original solution to vanish by the terminal Volterra uniqueness. Thus \(D(p)\ne0\). The detailed finite-radius implementation and the explicit truncation error are (38.28)–(38.30); their proof uses this first-order transformation, not the continuum normalization being established.</p>
<p>On each finite radial interval the raw point solution depends smoothly on \(p\) by the origin recursion, and the shell solution by its explicit regular initial data. Differentiating the original radial system and using its just proved bounded transfer gives \(\|\partial_p y(r,p)\|\le C(1+r)\): variation of parameters integrates a bounded energy derivative of the system matrix against a bounded solution. The conversion to \(z\) has the same derivative bound, since \(\partial_p\chi=O(r+\log r)\). Consequently
\[
 |D(p)-D(q)|\le C/r+Cr|p-q|
                  \le C'|p-q|^{1/2}
\]
by choosing \(r=|p-q|^{-1/2}\) sufficiently large. Hence \(D\), its magnitude, and a continuous phase \(\delta=\arg D\) are Hölder continuous with exponent one half on \(I\); nonvanishing and compactness bound the magnitude away from zero. We will use exactly this regularity. The point solution's gamma formula provides more regularity, but the shell proof does not assume it.</p>
<p>For real solutions at energies \(E_p,E_q\), direct differentiation gives the boundary identity
\[
 \frac{d}{dr}(G_pF_q-F_pG_q)
 =(E_p-E_q)(G_pG_q+F_pF_q).
 \tag{38.21}
\]
The \(\kappa/r\), potential and mass terms cancel in pairs. The origin boundary form vanishes as \(r^{2\gamma}\). Let \(N_{\mathcal L}(p,q)\) be the numerator \(G_pF_q-F_pG_q\) at radius \(\mathcal L\). Its integrated quotient by \(E_p-E_q\) is the radial scalar product on \((0,\mathcal L)\). Put \(a(p)=|D(p)|\), \(\theta_p=p\mathcal L+\eta(p)\log(2p\mathcal L)+\delta(p)\), and use the asymptotes
\(G_p=2A_p a(p)\cos\theta_p+O(\mathcal L^{-1})\),
\(F_p=-2B_p a(p)\sin\theta_p+O(\mathcal L^{-1})\).
The resulting leading antisymmetric numerator is
\[
 N_{\mathcal L}^{\,0}
 =2a(p)a(q)\{[B_pA_q-A_pB_q]\sin(\theta_p+\theta_q)
       +[B_pA_q+A_pB_q]\sin(\theta_p-\theta_q)\}.
\]
All errors are uniform on \(I\).</p>
<div class="proof"><p><strong>Controlling division by the diagonal zero.</strong> The difference \(N_{\mathcal L}-N_{\mathcal L}^{\,0}\) is \(O(1/\mathcal L)\), but dividing this estimate alone by \(p-q\) would be invalid. Both numerators vanish at \(p=q\). The exact raw solution has momentum derivative \(O(\mathcal L)\), so \(|N_{\mathcal L}|\le C\mathcal L|p-q|\). The leading expression has the bound \(C[\mathcal L|p-q|+|p-q|^{1/2}]\), from the Hölder phase/amplitude and the Lipschitz \(A,B,\eta\); the \(\log\mathcal L\) contribution is absorbed in \(C\mathcal L|p-q|\). Since \(E_p-E_q\) is comparable to \(p-q\) on \(I\), the integral of the error quotient on \(|p-q|\lt\mathcal L^{-2}\) is \(O(1/\mathcal L)\). On its complement its absolute integral is \(O(\log\mathcal L/\mathcal L)\). Both tend to zero under bounded compact tests. This explicitly controls the diagonal remainder.</p>
<p>The sum-phase coefficient is bounded because \(B_pA_q-A_pB_q=O(p-q)\). It tends to zero weakly: away from the diagonal approximate its integrable amplitude, including \(e^{i\delta(p)+i\delta(q)}\), in \(L^1\) by a smooth compact amplitude. The remaining phase derivative in \(q\) is \(\mathcal L+O(\log\mathcal L)\); integration by parts makes the smooth integral tend to zero, while the \(L^1\) approximation error is uniform because the exponential has unit magnitude. This same argument applies to every integrable off-diagonal amplitude below.</p>
<p>For the difference phase, multiplying its coefficient by \(p-q\) gives a Hölder function with diagonal value \(4E_p a(p)^2\). Indeed \(A_pB_p=p\) and \(dE_p/dp=p/E_p\). Subtracting this diagonal value leaves an integrable quotient \(O(|p-q|^{-1/2})\). Its integral on a diagonal strip of width \(\varepsilon\) is \(O(\sqrt\varepsilon)\), uniformly in \(\mathcal L\), and its complement vanishes by the preceding smooth-approximation argument. The Hölder phase correction \(\delta(p)-\delta(q)\) is handled in exactly the same way, since its sine difference divided by \(p-q\) has that same integrable bound.</p>
<p>It remains the universal kernel with phase \(\mathcal L(p-q)+[\eta(p)-\eta(q)]\log\mathcal L\), after the smooth \(p\)-dependent part \(\eta(p)\log(2p)\) is included in \(\delta\). On \(|p-q|\lt\mathcal L^{-1/2}\), deleting the Coulomb logarithmic difference changes the integral by \(O(\log\mathcal L/\sqrt{\mathcal L})\), by the Lipschitz bound on \(\eta\). On the complementary strip, integration by parts in \(q\), whose phase derivative has magnitude \(\mathcal L+O(\log\mathcal L)\), gives \(O((1+\log\mathcal L)/\sqrt{\mathcal L})\). The remaining sine kernel \(\sin(\mathcal L(p-q))/(p-q)\) tends to \(\pi\delta(p-q)\): subtract the diagonal test value, use its smooth or Hölder modulus to make the near-diagonal remainder integrable, and use the Abel/Dirichlet integral \(\int_{\mathbb R}\sin s/s\,ds=\pi\) and the same tail integration by parts. Thus the radial scalar product tends to \(4\pi E_p a(p)^2\delta(p-q)\), under compact smooth tests and also the Hölder-weighted tests used to normalize it.</p></div>
<p>Choose \(4\pi E|D_\kappa|^2=1\). In the explicit point solution, (38.20) then gives
\[
 \int_0^\infty (G_pG_q+F_pF_q)\,dr=\delta(p-q),\qquad
 |C_\kappa|^2=
 \frac{(2p)^{2\gamma}e^{\pi\eta}|\Gamma(\gamma+1+i\eta)|^2}
 {4\pi E\,\Gamma(2\gamma+1)^2}.
 \tag{38.22}
\]
This is a test-function limit, not an ordinary inner product of square-integrable eigenvectors. For a shell interior use its raw \(D_\kappa\) in the same normalization; its Hölder continuity is sufficient for the proof just given.</p>

<h3 id="radial-operator">The finite radial operator and its complete outer-box basis</h3>
<p>State counting requires a boundary problem, rather than a presumed continuum completeness theorem. On \(0\lt r\lt\mathcal L\), the radial expression is \(h_\kappa=J\,d/dr+W_\kappa(r)\), where
\[
 J=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad
 W_\kappa=\begin{pmatrix}m+V&\kappa/r\\ \kappa/r&V-m\end{pmatrix}.
\]
Take the maximal domain of locally absolutely continuous vectors with \(h_\kappa y\in L^2\), the automatic square-integrable origin condition, and \(F(\mathcal L)=0\). The weak-derivative lemma of C14 shows that every adjoint-domain vector has precisely that local absolute continuity. To check the singular endpoint for an inhomogeneous vector, variation of parameters in the convergent \(r^\gamma,r^{-\gamma}\) basis writes its source terms as bounded matrix multiples of
\[
 r^\gamma\int_r^{r_0}s^{-\gamma}f(s)\,ds,\qquad
 r^{-\gamma}\int_0^r s^\gamma f(s)\,ds .
\]
Cauchy–Schwarz bounds both by \(O(r^{1/2})\). Splitting off a fixed outer piece, which gives \(O(r^\gamma)\), and then taking the \(L^2\) norm of an arbitrarily small source tail, improves the remainder to \(o(r^{1/2})\). The irregular homogeneous coefficient is excluded by square integrability. Hence the origin boundary form of every two maximal-domain vectors vanishes. At the regular outer endpoint its annihilator is exactly \(F(\mathcal L)=0\), since its other component is unrestricted. This proves symmetry and identifies the adjoint boundary condition.</p>
<p>For a nonreal \(z\), let \(f_z\) be the origin-regular column, and \(g_z\) a column satisfying \(F(\mathcal L)=0\). Their determinant \(w_z=\det[f_z,g_z]\) is constant. It cannot vanish: a solution satisfying both endpoints would have zero boundary current, and the conjugate-energy identity would give \(2i\,\Im z\int\|y\|^2=0\). The Green kernel is explicitly
\[
 \mathcal G_z(r,s)=
 \begin{cases}-f_z(r)g_z(s)^T/w_z,&r\lt s,\\
              -g_z(r)f_z(s)^T/w_z,&r\gt s.
 \end{cases}
\]
Indeed its derivative away from \(s\) solves the homogeneous equation; at \(s\) its jump is \([f_zg_z^T-g_zf_z^T]/w_z=-J\). Multiplying by \(J\) gives the required identity delta. Therefore \(y(r)=\int\mathcal G_z(r,s)f(s)ds\) solves \((h_\kappa-z)y=f\), is locally absolutely continuous, and has the stated boundary/domain behavior by the preceding estimates. Near zero its size is bounded by \(Cr_<^\gamma r_>^{-\gamma}\), plus regular products. Its squared double integral is finite, because
\(\int_0^\varepsilon ds\,s^{-2\gamma}\int_0^s r^{2\gamma}dr=\varepsilon^2/[2(2\gamma+1)]\).
The integral resolvent is bounded and compact: approximate its square-integrable kernel in \(L^2\) by finite rectangular step kernels, whose operators have finite rank and whose norm error is bounded by their kernel \(L^2\) error. The onto ranges at \(z=\pm i\), together with symmetry, prove self-adjointness; closedness also follows from this everywhere-defined bounded inverse and its closed inverse graph.</p>
<p>The infinite-interval point operator is separately fixed by its endpoints. Its compact-smooth minimal radial operator is dense and symmetric. Any vector in an adjoint deficiency kernel at \(z=\pm i\) solves the same locally constructed homogeneous system and has only the regular origin branch, so its current vanishes at zero. At infinity its current derivative is \(2i\,\Im z\|y\|^2\), integrable for an \(L^2\) deficiency vector. The current has a limit, and a sequence of radii with \(y\to0\), supplied by square integrability, makes that limit zero. Integration of the current identity therefore forces the entire norm to vanish. Both deficiency kernels are zero. The closure's ranges at \(\pm i\) are closed by \(\|(h_\kappa\pm i)y\|^2=\|h_\kappa y\|^2+\|y\|^2\), and dense by the zero adjoint kernels, hence onto. This proves that the minimal radial closure is self-adjoint and that its compact-smooth vectors are a graph core. The angular direct sum is self-adjoint on the domain with square-summable component graph norms, by testing its adjoint component by component. Finite angular truncations converge in that graph norm, and the component cores then approximate every truncation. This justifies the full direct-sum core. No \(H^1\)-domain identification beyond C20's smaller charge range is imported.</p>
<p>Return now to the fixed-\(\kappa\) finite-interval operator. Its compact resolvent gives a complete discrete basis, by this consequence of <a href="ch14.html#spectral-theorem">C14's proved spectral theorem</a>: \(T=(h_\kappa^2+1)^{-1}\) is positive, compact and injective. Each spectral subspace \(T\ge\varepsilon I\) is finite dimensional, since an infinite orthonormal sequence there would have images separated by at least \(\sqrt2\varepsilon\). Their union is dense as \(\varepsilon\downarrow0\), because the omitted projections decrease to its zero kernel. Diagonalize \(T\) in those finite-dimensional spaces and the commuting Hermitian \(h_\kappa\) on each finite eigenspace. This gives its complete orthonormal energy eigenbasis. The infinite-radius scattering operator does not have a compact resolvent or a complete discrete scattering spectrum.</p>
<p><strong>Continuous phase and discrete level spacing.</strong> For a nonzero real raw radial solution define the continuous exact phase
\(\varphi_{\mathcal L}(p)=\arg[G_p(\mathcal L)/A_p-iF_p(\mathcal L)/B_p]\).
Its complex argument never vanishes, since that would make both radial components zero, contrary to uniqueness. It is differentiable in \(p\) at every finite radius by the raw ODE. The wall condition is exactly \(\varphi_{\mathcal L}(p)=n\pi\). Taking the second momentum derivative limit in (38.21) gives, at any such root,
\[
 \int_0^{\mathcal L}\|y_p\|^2dr
 =-\frac{G_p\,\partial_p F_p}{dE_p/dp},\qquad
 \varphi_{\mathcal L}'(p)
 =\frac{A_p(dE_p/dp)}{B_pG_p^2}
                 \int_0^{\mathcal L}\|y_p\|^2dr\gt0 .
\]
Here \(G_p\ne0\) at a wall root. All crossings are upward and strict, so an integer phase level cannot be crossed twice: a second upward crossing would require an intervening downward crossing or tangency at that same integer level, both excluded by this derivative formula.</p>
<p>The uniform asymptote is
\(\varphi_{\mathcal L}(p)=p\mathcal L+\eta(p)\log(2p\mathcal L)+\delta(p)+O(1/\mathcal L)\).
For adjacent interior roots, boundedness of \(\delta\) first gives spacing \(O(1/\mathcal L)\). Its Hölder estimate then sharpens this to
\(p_{n+1}-p_n=\pi/\mathcal L+O(\mathcal L^{-3/2})\), uniformly on a smaller interior compact interval; the smooth logarithmic-phase contribution is \(O(\log\mathcal L/\mathcal L^2)\). This is a statement about adjacent roots, not a derivative assigned to a discrete counting function. Direct integration of the asymptotic squares gives raw norm \(4E a(p)^2\mathcal L+O(\log\mathcal L)\): the oscillating cosine integral is bounded by phase integration by parts, and the \(O(1/r)\) remainder integrates to \(O(\log\mathcal L)\). Thus normalized local eigenstate weights, summed at their actual roots against compact momentum tests, are Riemann sums with density
\[
 \frac{\|y_p(r)\|^2}{4\pi E|D(p)|^2}\,dp .
\]
Uniform root spacing and continuity of the local raw state justify this weak limit. It proves the radial measure used in (38.22) and in the shell factor without presuming continuum completeness, excluding negative-energy electron states and making no threshold-uniform claim.</p>

""" +s[end:]
p.write_text(s,encoding="utf-8")
print("C38 Frobenius, gamma, Green kernel, Hölder delta and Prüfer measure repairs saved.")
