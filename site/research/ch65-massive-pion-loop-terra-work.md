# C65 massive SU(2) pion loop — bounded reviewed derivation

Owner: Terra; research only, separate from held massless C65-S01. Goal: derive the physical-mass one-loop 2→2 amplitude, l1–l4 ultraviolet counterterms, one-loop mass/decay-constant reparametrization, crossing and threshold. Full loops and epsilon-times-pole finite terms must be shown; no quoted formula is accepted as a derivation. The mathematical result was independently reviewed at SHA-256 5885559411a4d2419f542f6833047afdb801c2371728db26cabb7b1e7254f6c8; see ../reviews/ch65-massive-pion-luna-review.md. The original GL source-page convention and historical claims are not certified by that review. The following sections retain the derivation in the order developed.

## Model and first derived vertices

Use U=sqrt(1−π²/F²) I + iτ·π/F, isospin-symmetric leading mass M²=2B m_q>0 and Minkowski (+---). With χ=M² I, L2=F²/4 tr(∂U†∂U)+F²/4 tr(χU†+Uχ†). Its potential term is F²M² sqrt(1−π²/F²). Expanding gives constant F²M², −M²π²/2, −M²(π²)²/(8F²), and −M²(π²)³/(16F⁴). Combine the quartic term with (π·∂π)²/(2F²): the exact off-shell quartic vertex is i/F² times the sum over the three flavour pairings δabδcd[((p_a+p_b)²−M²)]. The mass quartic derivative contributes −i M²/F² to each pairing because four derivatives of (π²)² give 8 times the sum of pairwise deltas. On shell the 11→22 tree amplitude is (s−M²)/F², with s+t+u=4M². Unlike the massless case, the six-pion tadpole and the two-point tadpole do not vanish.

## Scalar integrals and threshold, derived

Work at d=4−2ε and 1/εbar=1/ε−γ_E+ln(4π). Wick-rotated, with the usual μ^(2ε) measure, the massive tadpole is I_E(M²)=μ^(2ε) Γ(ε−1)(M²)^(1−ε)/(4π)^(2−ε) = M²/(16π²)[−1/εbar−1+ln(M²/μ²)]+O(ε). Here this is the Euclidean scalar integral; translating its sign into Minkowski Feynman rules must be done explicitly in each graph.

The equal-mass scalar bubble divided by i/(16π²) is B_M(s)=1/εbar−∫₀¹dx ln[(M²−s x(1−x)−i0)/μ²]+O(ε). Derivation: combine denominators, shift q, use the Schwinger/Gaussian integral exactly as in massless S01; the mass changes Δ to M²−s x(1−x). Define the finite subtracted loop Jbar(s)=[B_M(s)−B_M(0)]/(16π²)=−(16π²)⁻¹∫₀¹dx ln[1−(s/M²)x(1−x)−i0]. This definition fixes Jbar(0)=0. At threshold s=4M² the integrand becomes ln[(2x−1)²], whose integral is −2, hence Jbar(4M²)=2/(16π²). For s>4M² the negative argument interval has length σ=sqrt(1−4M²/s), so Im Jbar(s)=σ/(16π), fixing the sign of the physical cut. The full O(ε) numerator and scalar master expansions must still be retained where needed before UV subtraction.

## Operator and source requirements

Fix one precise l1–l4 convention from an accessible original or explicitly identified later source, then expand the four operators in these coordinates and map their coefficients to the paper’s l_i. Derive the axial current from an external axial source (including l4) before eliminating M,F in favour of pole mass and Fπ; do not identify bare parameters with physical observables. Include external-leg residues and tadpole six-point diagrams. The physical threshold is s=4Mπ², t=u=0, and the perturbative parameter shifts must be applied consistently through p⁴. Dimensionally continue coefficients far enough that epsilon times 1/epsilon produces the finite polynomial.

Gasser and Leutwyler, Annals Phys. 158 (1984) 142–210, DOI 10.1016/0003-4916(84)90242-2, publisher record says it computes ππ scattering and pion mass corrections. Searchable transcription at https://www.academia.edu/22877684/Chiral_perturbation_theory_to_one_loop includes printed pp.179–182 section 17–18, but no original page image has been inspected in this extension. Treat the transcription as a source locator/comparison, not visual verification or a substitute for deriving the coefficients. The general source comparison must preserve source conventions and distinguish them from our MS-bar convention.

## Initial checklist, completed in the sections below

1. Derive two-point tadpole, pole shift and residue with all combinatorial factors, and external-source axial matrix element; evaluate integrals and counterterm poles.
2. Obtain l1–l4 tree contributions and all six-point tadpoles, and independently contract the three massive bubble channels including their tensor reduction and finite terms.
3. Sum all pieces, eliminate bare M,F in favour of Mπ,Fπ, verify local UV cancellation and scale independence, crossing, Cutkosky/partial-wave unitarity and both I=0 and I=2 threshold projections.
4. Compare the formula with the source under explicit page/convention limits, check it symbolically and numerically, and request independent review. The mathematical review has now passed; original GL page-level convention and historical-source coverage remain open.

## Two-point tadpole and axial-current logarithm (the local terms follow below)

In Euclidean signature split π=φ+η and write I=I_E(M²) above, with <ηaηb>=δab I and <∂μηa∂μηb>=−δab M² I after dropping the scaleless ∫d^dk 1. Odd one-derivative contractions vanish. Expanding the derivative quartic term gives I[(∂φ)²−M²φ²]/(2F²). Expanding the mass quartic term +M²(π²)²/(8F²) gives (N+2) M² I φ²/(4F²) for N=3, since 2φ²<η²>+4< (φ·η)² >=(2N+4)Iφ². Thus the loop-corrected quadratic Euclidean action is

1/2 [1+I/F²](∂φ)² + 1/2 M²[1+3I/(2F²)]φ².

After canonical normalization the loop-only pole mass becomes Mπ²=M²[1+I/(2F²)] and the external residue is Z=1−I/F², to this order. These statements include dimensional-regularization poles and must be supplemented by the l3 and l4 local terms. In particular the nonanalytic mass term is +M⁴ ln(M²/μ²)/(32π²F²), a useful comparison, not by itself the renormalized answer.

For the axial current, a local chiral variation gives J^a_μ=Fσ ∂μπa−Fπa∂μσ with σ=sqrt(1−π²/F²), up to the conventional overall generator/current sign. Thus J^a_μ=F∂μπa + [πa πb∂μπb−(π²/2)∂μπa]/F+O(π⁵). Contracting two quantum fields in the cubic current gives (1−N/2)I∂μφa/F=−I∂μφa/(2F) for N=3. Multiplying the one-field current coefficient by sqrt(Z)=1−I/(2F²) gives the loop-only Fπ=F[1−I/F²], again before the l4 local term and renormalization. Hence its nonanalytic term is −M² ln(M²/μ²)/(16π²F), which remains to be checked against an independently sourced expression. This current is the leading-action current; the external axial-source construction of the l4 current and its coefficient remains required.

## Massive rank-two bubble, exact in d

Define D0=q²−M²+i0, D1=(q+P)²−M²+i0, P²=s; use a common suppressed Minkowski normalization A=∫1/D0=∫1/D1 and B=∫1/(D0D1). By q→−q−P, ∫qμ/(D0D1)=−Pμ B/2. Write Tμν=∫qμqν/(D0D1)=a ημν+b PμPν. Its trace is d a+s b=A+M²B. From 2P·q=D1−D0−s, cancellation and shifted odd integrals give PμPνTμν=s A/2+s²B/4: specifically ∫(D1−D0)²/(D0D1)=2s A after scaleless terms vanish. Therefore

a=[A/2+(M²−s/4)B]/(d−1),
b=[(d−2)A/(2s)+(d/4−M²/s)B]/(d−1).

The apparent 1/s in b is removable after combining A and B and/or in contracted observables, provided the consistent tadpole normalization and s→0 limit are taken. These equations are algebraic DR identities; before using them in the amplitude the sign/convention relation of Minkowski A,B to the Euclidean tadpole above must be kept explicit. Their d dependence must not be set to four before poles are removed.

## Six-pion tadpole in the four-point vertex

In Euclidean coordinates the O(π⁶) leading-action terms are [(π²)(π·∂π)²]/(2F⁴)+M²(π²)³/(16F⁴). Write X=φ², Y=φ·∂φ, Z=(∂φ)². Expand π=φ+η and retain two η fields. The derivative term has expectation I[XZ−M²X²+(N+4)Y²]/(2F⁴). To see the coefficient, X<(η·∂φ+φ·∂η)²>=I X[Z−M²X], the cross term 4(φ·η)Y(η·∂φ+φ·∂η) contributes 4IY², and <η²>Y² contributes N IY²; contractions of one differentiated with one undifferentiated η vanish. The mass term gives 3(N+4)M² I X²/(16F⁴). For N=3 their sum is

Γ_E,tad^(4)=I/(2F⁴)[XZ+7Y²]+13M² I X²/(16F⁴).

This is the Euclidean local 1PI contribution before bubble tadpole pieces, l_i counterterms, residue factors, current normalization or conversion to an on-shell scattering amplitude. Signs for Minkowski vertices must be continued consistently; this expression is not yet a complete four-pion amplitude.

## Original-source transcription reconnaissance

The accessible OCR/text of GL (1984), printed pp.179–181, states the on-shell A(s,t,u) decomposition, its chiral-limit prior credit to Lehmann, the general crossing-symmetric p⁴ polynomial basis s², (t−u)², sM², M⁴, and the isospin/partial-wave conventions. OCR of Eq. (17.1) is visibly corrupted, so its coefficients have not been taken as verified. It distinguishes chiral-limit F and M² from physical Fπ and Mπ; mixing these is a major normalization hazard. Source text: https://www.academia.edu/22877684/Chiral_perturbation_theory_to_one_loop . Printed page images have not been inspected; the source is a comparison and provenance pointer only.

## Leading threshold normalization

At s=4M² and t=u=0, A(s,t,u)=3M²/F² while A(t,s,u)=A(u,t,s)=−M²/F². Thus T₀=3A(s,t,u)+A(t,s,u)+A(u,t,s)=7M²/F² and T₂=A(t,s,u)+A(u,t,s)=−2M²/F². With t_l^I=(64π)⁻¹∫₋₁¹dz P_l(z)T_I, the leading threshold values are a₀⁰=7M²/(32πF²), a₀²=−M²/(16πF²), with the dimensionless convention used in this work. Replacing M,F by their physical counterparts changes these only at p⁴, where the complete loop and counterterms are required.

## Candidate l3–l4 basis and tree parameter shifts (mapping provisional)

For the equal-mass, vanishing-external-field sector choose the invariant local operators α3[tr(χU†+Uχ†)]² + α4 tr(∂U†∂U) tr(χU†+Uχ†). Here χ=M²I and the chosen basis excludes a separate χ² operator; equivalence and the mapping to the original GL basis must still be proved with external sources, not simply assumed. In square-root coordinates tr(χU†+Uχ†)=4M²σ and tr(∂U†∂U)=2[F⁻² Z+F⁻⁴Y²+O(φ⁶)]. Consequently the α3 term is 16α3M⁴[1−φ²/F²] exactly, while α4 contributes 8α4 M²[F⁻² Z+F⁻⁴(Y²−XZ/2)+O(φ⁶)]. The quadratic Lagrangian therefore has kinetic factor 1+16α4 M²/F² and mass coefficient M²+32α3M⁴/F². Canonical normalization gives tree Mπ²=M²[1+(32α3−16α4)M²/F²]. If an axial source is coupled covariantly to the same invariant, the one-pion tree axial matrix element gives Fπ=F[1+8α4M²/F²], before loops. Hence defining l4=8α4 and l3=16α3−8α4 yields the conventional-looking tree forms Fπ/F=1+l4 M²/F² and Mπ²/M²=1+2l3M²/F². These are definitions until a source-consistent external-field basis and contact-term equivalence are checked. A secondary-source text (https://www.academia.edu/129132846/Thermal_pions_at_a_finite_isospin_chemical_potential, Eq. 10 transcription) gives l4=8α4 and l3=16α3+8α8−8α4; α8 was set to zero here rather than silently omitted. Its original page image has not been inspected.

## On-shell cuts as an independent target for the massive bubble calculation

The tree isospin amplitudes at invariant x are T0=(2x−M²)/F², T2=(2M²−x)/F² and T1=(y−z)/F². Put σ(x)=sqrt(1−4M²/x) and x-channel cosθ=(y−z)/(x−4M²). The tree waves are t0^0=(2x−M²)/(32πF²), t0^2=(2M²−x)/(32πF²), t1^1=(x−4M²)/(96πF²). Applying Im t_l^I=σ|t_l^I|² at one loop gives Im T0=σ(2x−M²)²/(32πF⁴), Im T2=σ(2M²−x)²/(32πF⁴), and Im T1=σ(x−4M²)(y−z)/(96πF⁴). In the direct s channel A=(T0−T2)/3, so Im A=σ(s)(s²−M⁴)/(32πF⁴); since Im Jbar(s)=σ(s)/(16π), the required coefficient of Jbar(s) is (s²−M⁴)/(2F⁴). In the t channel A(s,t,u)=(T2+T1)/2, giving the coefficient [3(t−2M²)²+(t−4M²)(s−u)]/(12F⁴) of Jbar(t), with u-channel coefficient by t↔u. Using s+t+u=4M² the t coefficient also equals [14M⁴+t(s+2t)−2M²(2s+5t)]/(6F⁴).

This fixes the two-pion discontinuities and supplies a sharp cross-check, not the UV pole or the scheme-dependent local finite polynomial; it does not replace the requested full massive bubble, tadpole and counterterm derivation. The same coefficients appear as a comparison in https://arxiv.org/pdf/hep-ph/9707394 (one-loop expression, indexed text only so far; original page image not inspected) and https://link.springer.com/article/10.1140/epjc/s10052-026-16005-3 (2026 paper); source attribution is to the original authors where appropriate, not to those later comparisons.

## Full d-dimensional bubble coefficients including tadpole terms

Let m=M², X=s−m, P=p1+p2, D0=q²−m, D1=(q+P)²−m; external p_i²=m, p1·P=s/2, p3·P=−s/2. For the s-channel two vertices, the delta_ ab delta_ij terms have coefficient X and the two mixed-flavour coefficients can be chosen as

L1=D0+m+2p1·q, L2=D1+m−s−2p1·q,
R1=D0+m−2p3·q, R2=D1+m−s+2p3·q.

For flavours 1122 the index sum is 3X²+X(L1+L2+R1+R2), so after the bubble symmetry factor and with A=∫1/D0, B=∫1/(D0D1), its result is [(s²−m²)/2] B + 2(s−m) A. This is the complete d-dimensional contribution with the common loop and F⁻⁴ normalization omitted; unlike the massless calculation the cancelled propagators leave A rather than zero.

For flavours 1212 the index sum is L1 R1 + L2 R2. Reduce each D_i², the linear q and the rank-two moment using the previous exact-d formulas; ∫D0/D1=∫D1/D0=s A, ∫qμ/D0=0, ∫qμ/D1=−Pμ A. The result after 1/2 is C_A(s,t) A+C_B(s,t) B with

C_A=(4dm−ds−2t)/[2(d−1)],
C_B=[4dm²−4dms+ds²+12m²−4ms−8mt+2st]/[4(d−1)].

At d=4, C_B=[14m²−10ms−4mt+2s²+st]/6. After crossing s↔t this is precisely the t-cut coefficient derived independently above. For d=4−2ε,

C_A=(8m−2s−t)/3 + ε(4m−s−2t)/9+O(ε²),
C_B=[14m²−10ms−4mt+2s²+st]/6 + ε(s−4m)(s−4m+2t)/18+O(ε²).

For this section use Minkowski A=μ^(2ε)∫d^dq/[i(2π)^d D0]=−I_E; then 16π² A=m[1/εbar+1−ln(m/μ²)]+O(ε), whereas 16π² B=1/εbar−∫dx ln[(m−s x(1−x)−i0)/μ²]+O(ε). Hence both displayed O(ε) coefficients contribute finite local terms. For the crossed t and u graphs in A(s,t,u), their combined ε×pole contribution is [4m²−3ms]/9+[t²+u²−2s²]/18, with s+t+u=4m. This is a derived *bubble-only* finite piece, not the complete amplitude: six-point and external-leg tadpoles and l_i counterterms still have to be included and the common d-dimensional prefactors consistently expanded.

## Assemble massive loop pole in leading-mass on-shell variables

Let A be the Minkowski tadpole above, so I_E=−A. Convert the six-pion Euclidean contribution to Minkowski signature and differentiate its local terms for external flavours 1122. The derivative term XZ contributes +2A(s−2m)/F⁴, the 7Y² term contributes −7As/F⁴, and the mass term contributes +(13/2)mA/F⁴, for a total A(−5s+5m/2)/F⁴. The loop-induced residue Z=1−I_E/F² gives four external legs a total multiplicative correction 1−2I_E/F²=1+2A/F²; multiplying the tree (s−m)/F² adds 2A(s−m)/F⁴. Their sum is A(−3s+m/2)/F⁴. These are the local tadpole and LSZ pieces, before l_i and physical-parameter redefinition.

The s bubble has tadpole coefficient 2(s−m); the t and u bubbles together have coefficient C_A(t,s)+C_A(u,s)=8m/3 at d=4 and s+t+u=4m. Combining these with the tadpole and residue therefore yields A(−s+7m/6). The B-pole coefficient is (s²−m²)/2+C_B(t,s)|d=4+C_B(u,s)|d=4. Since the pole of A is m/(16π² εbar), the total loop pole is

[(s−2m)²+(t−2m)²+(u−2m)²]/[3(16π² F⁴ εbar)].

This is a nontrivial direct graph result in leading-mass on-shell variables; our SymPy check verifies the polynomial identity. The l1 and l2 four-derivative tree structures have exactly the required squared forms. Mass/current counterterms and the shift from m,F to Mπ²,Fπ are treated in the following sections. The equality uses the leading on-shell relation; its perturbative correction in the final physical-variable expression is part of the reparametrization bookkeeping.

## Physical-parameter conversion and provisional complete on-shell formula

Use the α3,α4 basis above and the provisional map l1=4L1, l2=4L2, l3=16α3−8α4, l4=8α4. From the derived two-point and axial-current calculations, in the μ^(2ε), 1/εbar convention and at this order,

Mπ²=m {1 + m/F² [2l3^r −(1−ln(m/μ²))/(32π²)]},
Fπ=F {1 + m/F² [l4^r +(1−ln(m/μ²))/(16π²)]}.

After factoring μ^(−2ε) from each dimensionally continued bare coupling, the pole subtractions are l1^bare=l1^r−(1/6)/(16π² εbar), l2^bare=l2^r−(1/3)/(16π² εbar), l3^bare=l3^r+(1/4)/(16π² εbar), l4^bare=l4^r−1/(16π² εbar). Thus μ dl_i^r/dμ=−γ_i/(16π²), with γ=(1/3,2/3,−1/2,2). The first two cancel the derived four-point pole; the latter two cancel the mass and current poles. The α4 four-point contact is canceled in the fixed-(m,F) amplitude by its external-residue factors, while α3 has no four-pion term in these square-root coordinates; it returns through the physical pole-mass reparametrization. The stated equal-mass source-basis reduction appears below; general spacetime-dependent scalar/pseudoscalar-source equivalence remains outside the proof.

Set x=Mπ², f=Fπ, L=ln(x/μ²), s+t+u=4x. Define K=[(s−2x)²+(t−2x)²+(u−2x)²]/3, C_s=(s²−x²)/2, C_t=[14x²+t(s+2t)−2x(2s+5t)]/6, C_u by t↔u, and
P=−8x²/9+2xs/3+[t²+u²−2s²]/18−[K+2xs−5x²/2]L.

The assembled candidate through p⁴ is
A=(s−x)/f² + [C_s Jbar(s)+C_t Jbar(t)+C_u Jbar(u)]/f⁴
 + {2l1^r(s−2x)²+l2^r[(t−2x)²+(u−2x)²]+2l3^r x²+2l4^r x(s−x)}/f⁴
 + P/(16π² f⁴).

The conversion s−m=(s−Mπ²)+(Mπ²−m) fixes the positive l3 sign. At fixed physical x,f, l1,l2 running contributes −2K/(16π² f⁴), l3,l4 running contributes (−4xs+5x²)/(16π² f⁴), and dP/dlnμ contributes [2K+4xs−5x²]/(16π² f⁴), so they cancel. The independent reviewer passed this expression within the stated SU(2) model and subtraction convention; that verdict does not certify original GL source pages or the history.

As an independent comparison only, https://link.springer.com/article/10.1140/epjc/s10052-026-16005-3 displays the same Jbar coefficients. Its barred couplings compare with this convention under l_i^r=γ_i[bar l_i+ln(x/μ²)−1]/(32π²). Inserting this finite scheme translation makes all four coupling polynomials and the local finite polynomial agree. That later source is neither the original discovery source nor a substitute for checking every graph and α-basis equivalence.

## Threshold from the candidate formula

At threshold s=4x,t=u=0, Jbar(4x)=2/(16π²), Jbar(0)=0. The crossed amplitude A(0,4x,0) also has a Jbar(4x) term: its t-channel coefficient is x², contributing 2x²/(16π² f⁴); omitting it would shift both isospin threshold numerators. Substituting into T0=3A(s,t,u)+A(t,s,u)+A(u,t,s), T2=A(t,s,u)+A(u,t,s), and a0^I=T_I/(32π), gives the following NLO candidates:

a0^0 = 7x/(32π f²) + x²/(32π f⁴) {2(20l1^r+20l2^r+5l3^r+7l4^r)+[49−(63/2)L]/(16π²)},
a0^2 = −x/(16π f²) + x²/(32π f⁴) {4(4l1^r+4l2^r+l3^r−l4^r)+[4−3L]/(16π²)}.

Both braces have zero scale derivative with γ=(1/3,2/3,−1/2,2), and recover the leading threshold expressions above. The independent mathematical review covers both corrected threshold expressions under the same stated model and normalization.

## Source-basis reduction and axial-source l4 factor

For χ=mI, Cayley–Hamilton for U∈SU(2) gives tr(U²+U†²)=8σ²−4, while [tr(χU†+Uχ†)]²=16m²σ². Therefore the usual additional α8 invariant tr(χU†χU†+Uχ†Uχ†)=m²(8σ²−4) is, in this degenerate-mass sector, one half of the α3 invariant plus a field-independent contact. Replacing α3 by α3+α8/2 leaves pion Green functions unchanged and converts 16α3+8α8−8α4 into 16α3_eff−8α4. This is a proof for constant degenerate scalar source; it does not assert full equivalence for spacetime-dependent scalar/pseudoscalar sources.

For the α4 axial-current term, introduce local axial aμ=aμ^a τa/2 through DμU=∂μU−i{aμ,U}, and vary the invariant action with respect to aμ, with the same current sign convention as the leading current. At U=I+O(π), tr(χU†+Uχ†)=4m+O(π²); the α4 derivative operator is therefore (16α4m/F²) times the leading kinetic operator to one-pion order. Its direct one-pion axial vertex is multiplied by 1+16α4m/F²; the pole residue from the same kinetic term contributes sqrt(Z)=1−8α4m/F². Their product gives Fπ/F=1+8α4m/F²=1+l4m/F² at tree p⁴. Terms from differentiating the χ trace do not involve the axial field, and its O(π²) part cannot contribute to this one-pion tree matrix element. The full running l4 term additionally cancels the axial-current loop pole as shown above.

## Finite-constant bridge to the physical formula

The Minkowski tadpole has finite part m(1−L)/(16π²), while each bubble has finite part [−L+16π² Jbar(channel)]/(16π²), where here L=ln(m/μ²). After cancellation of the l1,l2 poles, the graph-derived fixed-parameter loop is

A_loop^finite = [C_s Jbar(s)+C_t Jbar(t)+C_u Jbar(u)]/F⁴
 + [−K L+m(−s+7m/6)+E]/(16π²F⁴),
E=(4m²−3ms)/9+[t²+u²−2s²]/18.

The E term is exactly the previously displayed crossed-graph O(ε) coefficients times their poles. To re-express the leading tree, write Δm=Mπ²−m and δF=(Fπ−F)/F; then (s−m)/F²=(s−Mπ²)/Fπ²+[Δm+2(s−m)δF]/F² to the required order, with Δm a mass-squared shift and δF dimensionless. Explicitly the finite loop part from that redefinition is [2ms−5m²/2](1−L)/(16π²F⁴), and its coupling part is [2l3^r m²+2l4^r m(s−m)]/F⁴. Adding the first to m(−s+7m/6)+E gives −8m²/9+2ms/3+[t²+u²−2s²]/18, while the logarithmic coefficient becomes −[K+2ms−5m²/2]L. Finally replace m,F by Mπ²,Fπ in already-p⁴ terms. This records the epsilon-times-pole and physical-parameter steps underlying the independently reviewed expression.

## Evaluation of the massive bubble between zero and threshold

For 0<s<4m set r=s/(4m), z=2x−1. Then 1−(s/m)x(1−x)=1−r+r z² and Jbar(s)=−(16π²)⁻¹∫₀¹dz ln(1−r+r z²). An elementary antiderivative is z ln(a+bz²)−2z+2 sqrt(a/b) arctan[z sqrt(b/a)] for a=1−r,b=r. The upper logarithm vanishes and the lower limit is zero, yielding

Jbar(s)=[2−2 sqrt(4m/s−1) arctan(1/sqrt(4m/s−1))]/(16π²), 0<s<4m.

The limiting values at zero and threshold are 0 and 2/(16π²), respectively. For s>4m the already derived i0 prescription supplies Im Jbar=σ/(16π); analytic continuation of the real part yields [2+σ ln((1−σ)/(1+σ))]/(16π²). This explicit one-dimensional evaluation supplements, but does not replace, the full amplitude derivation.

## Threshold repair following independent source comparison

The original research freeze 6d888b98 mistakenly set the loop of A(0,4x,0) to zero, although its crossed t-channel reaches 4x. Both threshold expressions above include that term; the previously displayed full amplitude, counterterms and scale cancellation are unchanged. The independent reviewer confirmed the correction and passed the successor within the stated mathematical scope.
