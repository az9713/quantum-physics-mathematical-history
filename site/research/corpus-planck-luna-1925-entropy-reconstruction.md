# Planck 1925: entropy from stationary-state counts

Status: author-side algebraic reconstruction from the original Academy article, printed pp.442–451. The article’s page images were opened sequentially; this note derives the principal oscillator and many-degree results but is not a diplomatic transcription of every line. The exact p.442 typography of (1) and some intermediate printed symbols remain unclear in the viewer image. The separate 1926 journal paper is not collated here.

## Source and claim boundary

Max Planck, “Über die statistische Entropiedefinition,” *Sitzungsberichte der Preußischen Akademie der Wissenschaften*, Physikalisch-Mathematische Klasse (1925), 442–451; p.442 gives the 23 July 1925 session. Original scan, public Google Books full view, University of Minnesota copy digitized 11 July 2016: https://books.google.com/books?id=9mHi9nMyrGAC. All ten printed article pages were opened as images in sequence in this author pass. The p.442 lower text is partly obscured by the reader toolbar; p.451 itself says that a later paper will explain the quantities \(P\) in (1) and (3) more closely. Accordingly, write Planck’s intended definition as \(S=k\log P\), but retain the original’s promised clarification as a conceptual limit.

The article begins by responding to Schrödinger’s recent discussion and Einstein’s criticism and says that it develops work Planck presented in December 1924. Do not identify this Academy paper with the distinct “Eine neue statistische Definition der Entropie,” *Zeitschrift für Physik* 35 (1926), 155–169, DOI 10.1007/BF01379996, whose original pages remain unread here.

## 1. State multiplicity, free energy, and the large-system step

Let \(s\) index stationary states with energies \(E_s\). The paper proposes an entropy \(S=k\log P\) for a closed body of specified energy, but p.451 says Planck intends to explain \(P\) in (1) and (3) more closely in a later paper. To avoid assigning a definition not fully settled on these pages, write \(g(E)\) for the number of states in the exact energy shell \(E\) when grouping the canonical sum. Planck’s canonical free-energy expression is
\[
F=-kT\log Z,\qquad Z=\sum_s e^{-E_s/(kT)}. \tag{A1}
\]
Grouping the states by energy gives \(Z=\sum_E g(E)e^{-E/(kT)}\). One energy shell contributes \(g(E)e^{-E/(kT)}\); if a single shell dominates the sum, then
\[
F\simeq E-kT\log g(E). \tag{A2}
\]
The first equality is exact only after the sum is restricted to that shell; the approximation to the full free energy requires concentration of the energy distribution. Identifying \(g(E)\) here with Planck’s \(P\) in the entropy proposal is precisely the point whose fuller definition he postpones; no equality \(F=E-TS\) is asserted without it. Planck’s prose invokes the overwhelming dominance of one term for a body with many degrees of freedom. This is a thermodynamic/large-system step, not an identity for every finite system.

## 2. \(N\) identical harmonic oscillators: exact count and Stirling entropy

Planck assigns each oscillator levels \(\epsilon_n=nh\nu\), \(n=0,1,2,\dots\). For total energy \(E=Rh\nu\), \(R\) is a nonnegative integer and the oscillator occupations satisfy \(n_1+\cdots+n_N=R\). Stars and bars gives the exact count
\[
P_N(R)=\binom{N+R-1}{R}=\frac{(N+R-1)!}{R!(N-1)!}. \tag{A3}
\]
This counts weak compositions of \(R\) among distinguishable oscillator sites; the quanta are not separately labeled. With \(r=R/N=E/(Nh\nu)\), Stirling’s formula yields, as \(N,R\to\infty\) with \(r\) fixed,
\[
\frac{S_{\rm shell}}{Nk}=\frac1N\log P_N(R)
=(1+r)\log(1+r)-r\log r+O\!\left(\frac{\log N}{N}\right). \tag{A4}
\]
Here \(S_{\rm shell}:=k\log P_N(R)\) is the entropy obtained by applying Planck’s proposed logarithm to this exactly counted shell. The finite count (A3) is exact under the equally spaced spectrum; (A4) is its thermodynamic approximation. The original p.444 displays the equivalent formula in terms of \(E/(Nh\nu)\). Its identification with Planck’s not-yet-fully-clarified \(P\) is source-qualified, not assumed as a general definition.

Differentiating only the leading entropy at fixed \(N\) gives
\[
\frac{1}{T}=\frac{\partial S}{\partial E}
=\frac{k}{h\nu}\log\frac{1+r}{r},\qquad
r=\frac{1}{e^{h\nu/(kT)}-1}. \tag{A5}
\]
This is a modern derivation from Planck’s multiplicity, not a claim that the finite integer count has a differentiable exact entropy. It depends on the thermodynamic/Stirling limit.

## 3. Most probable distributions over energy classes

The article next groups microstates by their energy populations. In a modern notation let \(g_j\) be the number of distinct stationary states of one element at energy \(\epsilon_j\), and let \(N_j\) of \(N\) elements occupy that energy class. Then
\[
\sum_jN_j=N,\qquad \sum_jN_j\epsilon_j=E,\qquad
\Omega(\{N_j\})=\frac{N!}{\prod_jN_j!}\prod_jg_j^{N_j}. \tag{A6}
\]
The multinomial factor assigns elements to energy classes; \(g_j^{N_j}\) chooses a stationary state for each element in class \(j\). This is the modern general-degeneracy reconstruction of Planck’s p.446 grouped-state count and constraints, not a character-for-character transcription of his subscripts.

Put \(w_j=N_j/N\). Stirling’s approximation to \(\log\Omega\), with Lagrange multipliers for normalization and fixed mean energy, gives
\[
\frac1N\log\Omega=-\sum_jw_j\log\frac{w_j}{g_j}+o(1),\qquad
w_j=\frac{g_j e^{-\beta\epsilon_j}}{Z_1},\quad
Z_1=\sum_jg_j e^{-\beta\epsilon_j}<\infty. \tag{A7}
\]
For a finite number of classes, stationarity of the Lagrange objective gives \(\log(w_j/g_j)+1+a+\beta\epsilon_j=0\); normalization fixes \(e^{-1-a}=Z_1^{-1}\). Planck’s relation \(dS/dE=1/T\) gives \(\beta=1/(kT)\). If distinct states share an energy, their multiplicity must be included in \(g_j\). For countably many classes, term-by-term Stirling needs separate control of occupied-class and entropy tails; the canonical construction also requires finite \(Z_1\) and a feasible mean energy. A modern exact alternative is the relative-entropy identity, for \(\pi_{\beta,j}=g_je^{-\beta\epsilon_j}/Z_1\):
\[
-\sum_jw_j\log\frac{w_j}{g_j}=\log Z_1+\beta\sum_jw_j\epsilon_j-D(w\|\pi_\beta),
\]
under finite \(Z_1\), finite mean energy, and finite relative entropy. Since \(D\ge0\), the canonical law maximizes this entropy when \(\beta\) is chosen to meet the feasible mean-energy constraint. This adds explicit hypotheses for an infinite spectrum. The class law reduces to Planck’s p.445 canonical weight when each energy class is nondegenerate.

For \(N\) independent elements the canonical partition function is \(Z_N=Z_1^N\), and the expected class fractions are \(w_j\). These canonical identities are exact for the stated independent-element model. Equating them with the exact microcanonical entropy count requires the usual ensemble/large-system concentration step; Planck’s article motivates that step through dominance of the largest grouped term.

## 4. A composite element with \(f\) independent oscillator degrees

Planck’s p.447 example combines \(f\) independent oscillator degrees, each with spacing \(h\nu\), into one element. The degeneracy at total quantum number \(n\) is the number of nonnegative integer \(f\)-tuples summing to \(n\):
\[
g_n^{(f)}=\binom{f+n-1}{n}=\frac{(f+n-1)!}{n!(f-1)!}. \tag{A8}
\]
The generating function follows from multiplying \(f\) geometric series:
\[
Z_f(x)=\sum_{n\ge0}g_n^{(f)}e^{-nx}
=(1-e^{-x})^{-f},\qquad x=\frac{h\nu}{kT}>0. \tag{A9}
\]
Thus the exact canonical probability of total energy \(nh\nu\) is negative-binomial:
\[
\Pr(n)=\binom{f+n-1}{n}(1-e^{-x})^f e^{-nx}. \tag{A10}
\]
Differentiating \(\log Z_f\) with respect to \(x\) gives
\[
\bar E=h\nu\,\mathbb E[n]=\frac{f h\nu}{e^x-1},\qquad
\operatorname{Var}(E)=(h\nu)^2\operatorname{Var}(n)
=\frac{f(h\nu)^2e^x}{(e^x-1)^2}. \tag{A11}
\]
Therefore
\[
\frac{\operatorname{Var}(E)}{\bar E^{2}}=\frac{e^x}{f}. \tag{A12}
\]
These reproduce the mean and relative fluctuation result printed on p.448 (Planck’s equations (25)–(26)); the equations above are derived from the exact model and do not depend on a Gaussian approximation.

For \(f=1\), (A10) is geometric and its most probable occupation is \(n=0\). For \(f>1\), the exact integer mode(s) follow from
\[
\frac{\Pr(n+1)}{\Pr(n)}=e^{-x}\frac{f+n}{n+1};
\]
the mode is determined exactly from that adjacent ratio: if \(a=(f-1)/(e^x-1)\), the mode is \(\lfloor a\rfloor\), with a tie between \(a-1\) and \(a\) when \(a\) is a positive integer. On p.447 Planck first prints the adjacent probability ratio (22), then the real equality root (23), and says to choose the nearest integer; p.448 gives the corresponding approximate most-frequent energy (24). The root \(n_*=(f-e^x)/(e^x-1)=a-1\) is exact as a real solution of \(\Pr(n+1)/\Pr(n)=1\), but nearest-integer rounding is not generally the exact mode. For example, with \(f=2\) and \(e^{-x}=6/11\), the root is 0.2, while \(\Pr(1)/\Pr(0)=12/11>1\) and \(\Pr(2)/\Pr(1)=9/11<1\), so the unique mode is 1. This distinction is a consequence of the discrete ratio, not an erratum claim. The real root can be negative when the integer mode is zero. The mean exceeds the peak; relative fluctuations shrink like \(f^{-1/2}\), so the distribution concentrates as \(f\) grows.

For fixed \(x>0\), the central limit theorem applied to the \(f\) independent geometric occupations gives
\[
\frac{E-\bar E}{\sqrt{\operatorname{Var}(E)}}\ \Longrightarrow\ \mathcal N(0,1)\quad(f\to\infty). \tag{A13}
\]
The exact energy remains discrete at finite \(f\); a continuous Gaussian density describes a coarse-grained large-\(f\) limit.

## 5. Normal coordinates and the gas boundary

On pp.449–451 Planck says that a solid body can sometimes be described using normal coordinates as independent periodic motions, provided frequency intervals are narrow enough to contain many oscillations while remaining nearly monochromatic. This makes the element-state counting method available in that model; it does not establish that every material’s normal modes are statistically independent under its actual interactions.

For a dilute ideal gas at high temperature, Planck states that phase-volume quantization makes the one-element state sum an integral and recovers the Sackur–Tetrode entropy constant. At lower temperature, only a limited number of terms in the sum may contribute appreciably; then the actual quantization of molecular motion must be supplied, and Planck says the strict solution was known only in a few special cases. At p.451 he says he intends a later treatment of points briefly raised here, including clarifying \(P\) in (1) and (3). These are limitations and announced future work, not a completed microscopic gas quantization theory.

## What remains separate

- The p.442 lower text and exact typography of printed equation (1) remain partly obscured by the reader toolbar. More substantively, p.451 says Planck will later explain (P) in (1) and (3); this note keeps \(g(E)\), the exact-shell multiplicity in the canonical grouping, distinct from his still-to-be-clarified \(P\).
- This is a reconstruction of the main count, most-probable distribution, oscillator mean and variance. It does not claim a diplomatic transcription of all intermediate equations (8)–(23), though the original page images pp.442–451 were opened and the principal formulas on pp.443–448 checked.
- The p.450 phase-cell volume assertion is Planck’s stated high-temperature route. No full molecular phase-space integral or indistinguishability derivation is supplied here.
- No equivalence to Gibbs or von Neumann entropy is asserted without specifying the state space, measure, ensemble, and limiting procedure.
- The 1926 *Zeitschrift für Physik* entropy article, the separate 1926 second-law justification, Einstein’s 1909 fluctuation paper, and von Laue’s original treatment remain distinct source/proof obligations.
