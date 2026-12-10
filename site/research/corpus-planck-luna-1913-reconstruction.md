# Planck 1913 equilibrium model: equation-by-equation reconstruction

Status: conditional equation reconstruction in progress; the 1913 article's source-page coverage and cited-textbook equation spot-checks are documented below, but no general entropy-growth theorem is claimed. Updated 2026-12-09.

## Source boundary and notation

Primary source: Max Planck, *Über das Gleichgewicht zwischen Oszillatoren, freien Elektronen und strahlender Wärme*, *Sitzungsberichte der Königlich Preussischen Akademie der Wissenschaften zu Berlin*, 1913 I, pp.350–363, presented 3 April 1913. Local official BBAW/DNB facsimile: `corpus-planck-luna-1913-sitzungsberichte.pdf`, SHA-256 `B0C35E8F24446049840156A5680A7BB435D8194F2CB7DCCF96D10F78338DE04D`. The institutional cover and all fourteen article page images have been visually inspected; equations (1)–(35) were read on those images. The text below reconstructs the displayed stationary balance algebra. It is not a diplomatic transcription or a proof that Planck's proposed microphysics is realized in nature.

### Cited textbook equations, selected image scope

The article's references to Planck's *Vorlesungen über die Theorie der Wärmestrahlung*, 2nd partly revised edition (Leipzig: J. A. Barth, 1913), were checked against the public Google Books full-view scan, catalogued as a University of Michigan copy, 206 pages: <https://books.google.com/books?id=k21KAAAAMAAJ>. I visually inspected selected page images, not the whole textbook: printed p.135, eq.(205); p.148, eq.(233); p.155, eqs.(247)–(250); p.159, eq.(265); p.160, eq.(268); and p.162, eq.(273). Equation (205) gives the oscillator's quadratic energy; (233) gives the differential absorption balance; (249) states the absorbed-energy rate \(dU/dt=\mathfrak J/(4L)\), and (250) its total for \(N\) oscillators; (265) gives the no-emission/emission probability ratio in terms of the proportionality factor and exciting intensity; (268) fixes that factor; (273) is the blackbody spectral-intensity formula imported as equation (27) of the article. The identification of \(L=\mu/e^2\) follows from (205), (233), and the electron-coordinate convention stated on article p.354: (205) writes \(U=Kf^2/2+L\dot f^2/2\), while (233)'s field-work term is \(\mathcal E\,df\), so \(f\) is the signed dipole coordinate in Planck's convention. For a charge \(-e\) with physical displacement \(x\), this gives \(f=-ex\). The kinetic energy is quadratic, so \(\mu\dot x^2/2=\mu\dot f^2/(2e^2)\), giving \(L=\mu/e^2\) by coefficient comparison. The article p.354 equation (3) therefore has \(dU/dt=e^2\mathfrak J/(4\mu)\), and the time to absorb \(h\nu\) is \(\tau_\nu=4\mu h\nu/(e^2\mathfrak J_\nu)\). This targeted collation verifies these cited normalizations and conventions only; it does not claim a full reconstruction of the textbook or its intervening arguments.

Let \(\nu\) label oscillator frequency, \(q\geq0\) free-electron speed, \(V\) the fixed volume, and \(\mu\) the electron mass. Planck uses \(N_\nu d\nu\) for the fixed number of oscillator sites in a frequency interval, \(N'_\nu d\nu\) for occupied/complete oscillators, and \(N''_\nu d\nu=(N_\nu-N'_\nu)d\nu\) for positive residual oscillators with their electron absent. \(N''_q dq\) is the number of free electrons with speeds in \([q,q+dq]\), and \(N''=\int_0^\infty N''_\nu d\nu=\int_0^\infty N''_q dq\) expresses charge conservation. The symbols \(\zeta_\nu\in(0,1)\), \(\eta_\nu=1-\zeta_\nu\), and \(\mathfrak J_\nu\) denote, respectively, no-emission probability at a threshold, emission probability there, and the incident spectral intensity exciting that oscillator.

## Hypotheses actually used

The stationary calculation is conditional on the following model rules, not deductions from the quantum hypothesis alone:

1. There are many sufficiently separated linear oscillators in a rigid, reflecting cavity; the frequency count \(N_\nu\) is prescribed. Free electrons are treated as point particles with an isotropic speed distribution. The rest oscillator is taken infinitely massive for the collision kinematics and remains inert until it captures an electron.
2. A passing electron of speed \(q\) is captured when its minimum impact distance is below \(r_\nu=f_\nu/q\). The nonnegative parameter \(f_\nu\) is independent of \(q\), but Planck allows it to depend on the oscillator and the local radiation field.
3. A captured electron loses all its incoming kinetic energy to radiation at frequency \(\nu\); electrical binding energy is stored latently. The restored oscillator then absorbs continuously at the rate Planck imports from his radiation theory, \(dU/dt=\mathfrak J_\nu/(4L_\nu)\), with \(L_\nu=\mu/e^2\); the coefficient comparison from textbook (205)/(233) and the article p.354 footnote are proved above. Thus the time to absorb one element \(h\nu\) is \(\tau_\nu=4\mu h\nu/(e^2\mathfrak J_\nu)\).
4. Emission is possible only at thresholds \(U=n h\nu\). At a threshold it occurs with probability \(\eta_\nu\) and emits the electron plus the entire current oscillator energy \(n h\nu\). A fraction \(\sigma\in(0,1)\) goes into radiation as \(\sigma h\nu\); the electron carries kinetic energy \((n-\sigma)h\nu=\mu q^2/2\). The conditional law of \(\sigma\) is Planck's added local statistical law, not independently derived from mechanics.
5. The probability ratio is \(\eta_\nu^{-1}-1=\zeta_\nu/(1-\zeta_\nu)=p_\nu\mathfrak J_\nu\), with \(p_\nu=3c^3/(32\pi^2h\nu^3)\), as checked against the selected textbook equations (265) and (268). The same \(\zeta_\nu\) controls the geometric oscillator-band recurrence.
6. Capture and emission counts are treated by dilute-gas swept-volume counting. The stationary balance equations below assume the isotropic electron distribution and the capture geometry are valid and that the displayed integrals converge.

Planck explicitly says the local statistical law has no independent derivation here (pp.350–351, 355), and that a model derivation alone would not prove its law true in nature (p.351). He says the general entropy-increase argument in §7 is still to be supplied and only conjectures it should present no fundamental difficulty (pp.362–363).

## Equations (1)–(16): capture/occupation balance

Equation (1) fixes the oscillator-site count:
\[
\int_0^\infty N_\nu\,d\nu=N.
\]
The capture rule (2) is \(q r_{\min}<f_\nu\), hence a speed-\(q\) electron sees the capture sphere radius \(r_\nu=f_\nu/q\) (14). This is a stipulated hard capture cross section \(\pi f_\nu^2/q^2\).

On absorption of \(h\nu\), an oscillator with energy in \([(n-1)h\nu,nh\nu)\) advances by one band. If \(w_n\) is the fraction in band \(n\), stationarity of band flow gives (11)–(12)
\[
w_{n+1}=\zeta_\nu w_n,\qquad \sum_{n\ge1}w_n=1,
\qquad w_n=(1-\zeta_\nu)\zeta_\nu^{n-1}.
\]
Consequently the lowest-band population is \(N'_\nu(1-\zeta_\nu)\) (13). This is a geometric distribution over energy bands, not a discrete oscillator eigenstate law.

For isotropic electron speeds, the number in \((q,q+dq)\) and solid angle \(d\Omega\) is \(N''_q dq\,d\Omega/(4\pi)\). In time \(\tau_\nu\), one residual oscillator sweeps a cylinder of cross-section \(\pi f_\nu^2/q^2\) and length \(q\tau_\nu\). Dividing the total swept volume by \(V\) and integrating directions yields Planck's capture count (15); integrating over speeds and equating to the number of oscillators restored from their lowest band gives (16):
\[
\frac{\pi f_\nu^2\tau_\nu N''_\nu}{V}
\int_0^\infty N''_q\frac{dq}{q}
=N'_\nu(1-\zeta_\nu).
\tag{R16}
\]
This calculation presupposes a homogeneous dilute gas and ignores correlations between electron trajectories and targets.

## Equations (17)–(20): radiation energy balance

During \(\tau_\nu\), the complete oscillators absorb \(N'_\nu d\nu\,h\nu\) (17). Captured electrons radiate their lost kinetic energy; weighting the swept-volume count by \(\mu q^2/2\) gives (18):
\[
\frac{\pi\mu f_\nu^2\tau_\nu N''_\nu}{2V}
\int_0^\infty N''_q q\,dq.
\]

The threshold-emission fraction has density (8)
\[
\rho_\nu(\sigma)=\frac{\zeta_\nu\ln\zeta_\nu}{\zeta_\nu-1}\,\zeta_\nu^{-\sigma},\qquad 0<\sigma<1.
\]
Its normalization follows directly from
\[
\int_0^1\zeta^{-\sigma}d\sigma=\frac{\zeta^{-1}-1}{-\ln\zeta}
=\frac{1-\zeta}{-\zeta\ln\zeta}.
\]
The mean radiative fraction is
\[
\mathbb E[\sigma]=\frac{1-\zeta+\ln\zeta}{(1-\zeta)\ln\zeta},
\]
as obtained by integrating \(\sigma\rho(\sigma)\). In one absorption interval, the number of emitted threshold electrons is \(N'_\nu(1-\zeta_\nu)\); multiplying by \(h\nu\mathbb E[\sigma]\) gives Planck's radiative emission term (19),
\[
N'_\nu h\nu\,\frac{1+\ln\zeta_\nu-\zeta_\nu}{\ln\zeta_\nu}.
\]
Balancing this plus (18) against absorption (17) gives (20):
\[
\frac{\pi\mu f_\nu^2\tau_\nu N''_\nu}{2V}
\int_0^\infty N''_q q\,dq
=N'_\nu h\nu\,\frac{\zeta_\nu-1}{\ln\zeta_\nu}.
\tag{R20}
\]
The right side is positive for \(0<\zeta<1\). Equations (16) and (20) are source balance conditions; they do not alone determine a time-dependent relaxation law. They do, however, jointly constrain a stationary mixture. Define the shared electron moments \(I_{-1}=\int_0^\infty N''_q\,dq/q\) and \(I_1=\int_0^\infty N''_q q\,dq\). For each populated frequency with \(f_\nu^2N''_\nu\tau_\nu>0\), divide (20) by (16):
\[
\frac{\mu I_1}{2I_{-1}}=\frac{h\nu}{-\ln\zeta_\nu}=:\frac1{\beta_\nu}.
\]
If \(I_{-1},I_1\) are finite and positive, the left side is common to all oscillator species. Hence \(\beta_\nu=\beta>0\) is the same across every populated frequency. This derives a common inverse-energy parameter directly from the two stationary balances, without comparing different one-species systems or imposing the blackbody law.

## Equations (21)–(26): the electron speed distribution

Equation (21) counts losses of free electrons to capture; equation (22) is just energy conservation at a threshold,
\[
n-\sigma=\frac{\mu q^2}{2h\nu},
\]
and differentiation at fixed integer \(n\) gives (23),
\[
d\sigma=-\frac{\mu q}{h\nu}\,dq.
\]
Combining the threshold-event population \(N'_\nu w_n(1-\zeta_\nu)\), the density \(\rho_\nu\), and this Jacobian gives the emission contribution per speed interval. Equating it to the capture loss gives Planck's (24):
\[
\frac{\pi N''_q}{Vq}\int_0^\infty N''_\nu f_\nu^2\tau_\nu\,d\nu
=\frac{\mu q}{h}\int_0^\infty\frac{N'_\nu}{\nu}
(\zeta_\nu-1)\ln\zeta_\nu\,
\zeta_\nu^{\mu q^2/(2h\nu)}d\nu.
\tag{R24}
\]
For fixed \(q,\nu\), write \(K=\mu q^2/(2h\nu)=n-\sigma\). The number emitted from band \(n\), per \(dq\) during its one-element absorption interval, is proportional to \(w_n(1-\zeta)\rho(\sigma)|d\sigma/dq|\). Substitution gives the exact kernel identity \(\zeta^{n-1}(1-\zeta)^2[\zeta\ln\zeta/(\zeta-1)]\zeta^{-\sigma}(\mu q/(h\nu))dq=(\mu q/(h\nu))(\zeta-1)\ln\zeta\,\zeta^K dq\). This verifies both the Jacobian and the source factor in (24). The left side retains the frequency-specific interval \(\tau_\nu\) because it counts captures over the same energy-gain interval used for the emitting species. Substituting (16) into the right side replaces \(N'_\nu(1-\zeta_\nu)\) by \(\pi f_\nu^2\tau_\nu N''_\nu I/V\), where \(I=\int_0^\infty N''_u\,du/u\); the factor \(\zeta_\nu-1=-(1-\zeta_\nu)\) cancels the emission-probability denominator. Thus (24) becomes
\[
\int_0^\infty f_\nu^2\tau_\nu N''_\nu d\nu\left\{\frac{N''_q}{q}+\frac{\mu q}{h\nu}\ln\zeta_\nu\,\zeta_\nu^{\mu q^2/(2h\nu)}I\right\}=0.
\]
This is the bracket Planck displays below (24). Using the common \(\beta\) obtained from (16)/(20), we have \(\ln\zeta_\nu/(h\nu)=-\beta\) and \(\zeta_\nu^{\mu q^2/(2h\nu)}=e^{-\beta\mu q^2/2}\). The bracket is therefore independent of \(\nu\), and the weighted identity reduces to
\[
\left[\frac{N''_q}{q}-\mu\beta q I_{-1}e^{-\beta\mu q^2/2}\right]
\int_0^\infty f_\nu^2\tau_\nu N''_\nu\,d\nu=0.
\]
If at least one oscillator species has positive capture weight and the frequency integral is finite, it follows that
\[
N''_q=\mu\beta I_{-1}q^2e^{-\beta\mu q^2/2}.
\]
Thus the shared stationary electron distribution is Maxwell-shaped for the mixture under the stated moment and positive-weight hypotheses. This derivation uses Planck's stationary equations (16), (20), and (24); it does not establish that an arbitrary initial distribution approaches this law. The common-time interpretation of aggregating frequency-dependent \(\tau_\nu\) intervals in (24) remains a model-level limitation.

### Modern common-time rate comparator (additional convention)

The source's (21)–(24) count capture and emission events over each frequency's own one-element absorption interval \(\tau_\nu\). A consistent common-time rate model can be defined, but it is an added convention: assume each band's counted interval is a cycle of duration \(\tau_\nu>0\), its long-time mean event flux equals its per-cycle count divided by \(\tau_\nu\), and fluxes from different bands add linearly into the shared electron pool. Divide both sides of the source's (24) by the appropriate \(\tau_\nu\) inside each frequency contribution. This gives the common-time rate balance
\[
\frac{\pi N''_q}{Vq}\int_0^\infty N''_\nu f_\nu^2\,d\nu
=\frac{\mu q}{h}\int_0^\infty\frac{N'_{\nu}}{\nu\tau_\nu}
(\zeta_\nu-1)\ln\zeta_\nu\,
\zeta_\nu^{\mu q^2/(2h\nu)}d\nu.
\tag{R24-rate}
\]
This is not Planck's printed equation; it is the rate-normalized form under the cycle-flux convention above. For each band, (16) says
\[
\frac{N'_{\nu}(1-\zeta_\nu)}{\tau_\nu}
=\frac{\pi f_\nu^2N''_\nu I_{-1}}{V}.
\]
Insert this into the right side of (R24-rate), use \((\zeta-1)\ln\zeta=(1-\zeta)(-\ln\zeta)\), and apply the already-derived common \((-\ln\zeta_\nu)/\nu=\beta h\). Then the rate equation becomes
\[
\frac{\pi}{V}\left[\frac{N''_q}{q}
-\mu\beta qI_{-1}e^{-\beta\mu q^2/2}\right]
\int_0^\infty f_\nu^2N''_\nu\,d\nu=0.
\]
For finite positive moments and a nonzero finite capture weight this again forces \(N''_q=\mu\beta I_{-1}q^2e^{-\beta\mu q^2/2}\). Thus the Maxwell-shaped stationary law survives this particular common-time completion. The calculation provides a coherent modern rate interpretation of the aggregate balance; it does not show that Planck intended this interpretation, establish a unique finite-frequency dynamics, prove existence of the assumed renewal rates, or imply relaxation from arbitrary initial data.

Normalizing with \(\int_0^\infty q^2e^{-aq^2}dq=\sqrt\pi/(4a^{3/2})\) gives (26):
\[
N''_q=\frac{4N''}{\sqrt\pi}\left(-\frac{\mu\ln\zeta_\nu}{2h\nu}\right)^{3/2}
q^2\zeta_\nu^{\mu q^2/(2h\nu)}.
\]
This is a rigorous normalization identity for the stationary form, conditional on \(0<\zeta<1\), finite positive \(N''\), and a common \(\beta\). It is not a proof that arbitrary initial electron distributions converge to it.

## Equations (27)–(32): temperature and mass action

Planck now chooses the blackbody spectral intensity as the empirical temperature coordinate (27),
\[
\mathfrak J_\nu=\frac{32\pi^2h\nu^3}{3c^3}\frac{1}{e^{h\nu/(kT)}-1}.
\]
This radiation spectrum is input here, not derived from the oscillator/electron kinetic model in this article. Using (4)–(5),
\[
\frac{\zeta_\nu}{1-\zeta_\nu}=p_\nu\mathfrak J_\nu
=\frac{1}{e^{h\nu/(kT)}-1}
\quad\Longrightarrow\quad \zeta_\nu=e^{-h\nu/(kT)}.
\tag{R28}
\]
Hence \(\beta=1/(kT)\) and (26) becomes the normalized Maxwell speed density (29):
\[
N''_q=\frac{4N''}{\sqrt\pi}\left(\frac{\mu}{2kT}\right)^{3/2}
q^2e^{-\mu q^2/(2kT)}.
\]
Direct Gaussian integration gives \(\langle q^2\rangle=3kT/\mu\), so (30) is \(\frac12\mu\langle q^2\rangle=\frac32kT\).

From (29),
\[
\int_0^\infty N''_q\frac{dq}{q}
=\frac{2N''}{\sqrt\pi}\sqrt{\frac{\mu}{2kT}}.
\]
Substitution into capture balance (16), followed by (28), gives (31):
\[
\frac{N''_\nu N''}{N'_\nu V}
=\sqrt{\frac{kT}{2\pi\mu}}\,
\frac{1-e^{-h\nu/(kT)}}{f_\nu^2\tau_\nu}.
\]
Now substitute \(\tau_\nu=4\mu h\nu/(e^2\mathfrak J_\nu)\) and (27). Since
\[
\frac{1-e^{-x}}{\tau_\nu}
=\frac{8\pi^2e^2\nu^2}{3\mu c^3}e^{-x},\qquad x=\frac{h\nu}{kT},
\]
equation (32) follows:
\[
\frac{N''_\nu N''}{N'_\nu V}=K_\nu(T),\qquad
K_\nu(T)=\frac{4\pi\nu^2e^2}{3c^3\mu f_\nu^2}
\sqrt{\frac{2\pi kT}{\mu}}e^{-h\nu/(kT)}.
\]
This is Planck's mass-action form for a neutral oscillator breaking into a positive residual oscillator and a shared free electron. His statement that \(K_\nu\) depends only on oscillator type and temperature requires the additional determination of \(f_\nu\)'s radiation/temperature dependence; p.362 defers that thermodynamic step.

## Equations (33)–(35): a proved finite-species closure

For a finite set of oscillator species \(i=1,\ldots,m\) with fixed totals \(N_i>0\), fixed \(T>0\), and fixed positive parameters \(f_i\), define \(K_i=K_{\nu_i}(T)>0\). Equations (33) and (32) are
\[
n'_i+n''_i=N_i,\qquad \frac{n''_i n_e}{n'_iV}=K_i.
\]
Eliminating \(n'_i\) gives Planck's (34):
\[
n''_i=\frac{N_i}{1+n_e/(K_iV)}
=\frac{N_iK_iV}{n_e+K_iV}.
\]
Charge conservation \(n_e=\sum_i n''_i\) is (35), a scalar fixed-point equation
\[
n_e=F(n_e):=\sum_{i=1}^m\frac{N_iK_iV}{n_e+K_iV}.
\]
There is exactly one positive solution: \(F\) is continuous and strictly decreasing on \([0,\infty)\), \(F(0)=\sum_iN_i>0\), and \(F(x)\to0\) as \(x\to\infty\). Therefore \(F(x)-x\) is strictly decreasing, positive at zero and negative for large \(x\), so it has a unique zero. This proves a unique stationary *population closure* for this finite species model once the constants are fixed. It is not a dynamical stability or entropy theorem.

For a continuum of frequencies, the analogous equation is
\[
n_e=\int_0^\infty\frac{N_\nu K_\nu V}{n_e+K_\nu V}\,d\nu.
\]
Existence and uniqueness follow under \(N_\nu\ge0\), \(0<\int N_\nu d\nu<\infty\), and measurable \(K_\nu>0\) a.e.: the right side is continuous by dominated convergence, strictly decreasing when oscillator mass is nonzero, equals \(\int N_\nu d\nu\) at zero, and tends to zero at infinity. These hypotheses formalize a mathematical consequence of (32)–(35), not Planck's unfinished entropy argument.

## What the derivation does not prove

- Section 7, pp.362–363, announces the need to show nondecrease of total entropy from every initial energy distribution and to identify its maximum with thermodynamic equilibrium. Planck supplies no entropy functional, state evolution equation, or proof there; he explicitly presents the proof as an expectation. The general assertion is therefore recorded as an unproved historical claim, not an open theorem we can “finish” without adding hypotheses.
- The paper does not specify a complete finite-state or continuum Markov generator for oscillator thresholds, radiation redistribution, electron transport/collisions, and charge conservation. A detailed-balance Markov H-theorem would require such a generator and rates; adding one would be a new model and must be labeled as such.
- Equation (27) inserts the blackbody law. This paper does not derive that spectral law from (1)–(26). It then derives compatible electron statistics and an oscillator/free-electron mass-action relation, conditional on Planck's earlier radiation result and the local capture parameter \(f_\nu\).
- The p.362 claim that the dissociation coefficient's temperature dependence can be deduced thermodynamically, and that \(f_\nu\) can then be determined from local intensity, is deferred. Until specified, \(K_\nu(T)\) is conditional on the value of \(f_\nu\).
- Source §6 calls equations (16), (20), and (24) necessary and sufficient for stationarity. The reconstruction above obtains a common \(\beta\) from the per-frequency quotient (20)/(16), then the Maxwell kernel from (24), assuming one shared speed distribution and finite positive moments. The common-time cycle-flux convention is one explicit possible rate completion; Planck does not specify it, a unique full process, or a convergence theorem.

## Work still required before using this as a full section

1. Selected images of the cited equations (205), (233), (249), (265), (268), and (273) in Planck's 1913 second-edition *Vorlesungen über die Theorie der Wärmestrahlung* have now been inspected as listed above; the coefficient comparison deriving \(L_\nu=\mu/e^2\) from (205) and (233) is included. The full textbook remains uncollated.
2. Compare the original printed symbols in (3), (15)–(16), and (21)–(24) against the extracted scan one final time. A common-time cycle-flux closure is now derived above as an explicitly added modern convention; it remains unknown whether Planck intended it, and no finite-frequency stochastic process has been specified by the source.
3. Coordinate Terra's successor recheck of the exact source-status statements and the note after the cited-textbook collation.
4. The bounded derivation is integrated in C01-S01. Keep §7 as a historical, explicitly unproved assertion and state the finite unique-root theorem only under its stated modern assumptions.
