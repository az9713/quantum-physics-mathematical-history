# C61 finite-regulator BRST Ward identity

## Claim and boundary

For a finite-dimensional regulated field integral whose integration domain is preserved by the C61 BRST change of variables, whose regulated action is BRST invariant, and whose Berezinian is one, the connected generating functional and its formal Legendre transform satisfy the C61 Slavnov–Taylor identity. This is a direct finite-regulator Ward-identity derivation. It is not the Quantum Action Principle (QAP): it says nothing about locality of a breaking for a regulator that violates the symmetry, nor about the forest-renormalized continuum limit.

Use the Chapter 61 transformations and source-left action

\[
\Sigma[\varphi,K,L]=S_{\mathrm{inv}}+s\Psi
+\int d^4x\,[K_{W\mu}^a sW^{a\mu}+K_\Phi s\Phi
+K_{\Phi^\dagger}s\Phi^\dagger+L^a sc^a].
\tag{1}
\]

The external sources are inert under this BRST change. Nilpotence and invariance imply `sΣ=0`: the invariant action and `sΨ` vary to zero, and `s(K_A sφ^A)=(-1)^|K_A| K_A s^2φ^A=0`, while `s(L sc)=L s^2c=0`.

## Berezinian calculation at finite dimension

Let the regulated coordinates be \(q^A\), of Grassmann parity \(\epsilon_A\), and write the change of variables with the odd parameter on the **left**:

\[
q'^A=q^A+\theta R^A(q),\qquad |R^A|=\epsilon_A+1,\qquad R^A=sq^A.
\]

Use left coordinate derivatives. Their graded product rule gives

\[
\frac{\partial_L(\theta R^A)}{\partial q^B}
=(-1)^{\epsilon_B}\theta\frac{\partial_LR^A}{\partial q^B}.
\]

The diagonal increment is \((-1)^{\epsilon_A}\theta\,\partial_LR^A/\partial q^A\). The Berezinian's first variation is the supertrace of that increment; the supertrace weight cancels this parity sign:

\[
\operatorname{Ber}\!\left(\delta^A{}_B+\frac{\partial_L(\theta R^A)}{\partial q^B}\right)
=1+\theta\sum_A\frac{\partial_LR^A}{\partial q^A}.
\tag{2}
\]

This is the coordinate divergence for this left-parameter convention, not \(\operatorname{Str}(\partial R)\) with the unmodified usual supertrace. For one odd coordinate \(\eta\) and an inert odd coefficient \(c\), take \(R=c\eta\). Then \(\partial_LR/\partial\eta=-c\), while \(\partial_L(\theta c\eta)/\partial\eta=\theta c\). The one-dimensional odd Berezinian is the reciprocal, \(\operatorname{Ber}(1+\theta c)=(1+\theta c)^{-1}=1-\theta c\), in agreement with (2).

Thus the measure is invariant if the sum in (2) vanishes. For a finite set of C61 field modes this sum can be checked componentwise. The W variation has no diagonal derivative from `partial c`; its field-dependent diagonal trace is the trace of the adjoint action `ad_c`, which is zero because each SU(2) adjoint generator is traceless. The scalar-doublet variation is a linear generator \(igc^aT^a\) (and its conjugate), whose component trace is proportional to `tr T^a=0`. For the ghost, `sc^a=-(g/2)epsilon^{abc}c^bc^c`; differentiating with respect to the same color component gives a repeated epsilon index and zero. The `bar c` variation is `b`, independent of `bar c`, and `sb=0`. Hence the unprojected finite-dimensional BRST vector field has zero coordinate divergence in this convention.

A mode truncation or other regulator must still preserve the transformation domain and nilpotence/invariance; an arbitrary projection of nonlinear products need not do so. The conclusion below assumes a regulator for which these properties hold. The component trace calculation alone does not construct such a regulator or prove that B12's forest prescription is equivalent to one.
## Change of variables and connected identity

Define the regulated generating functional formally by

\[
Z[J,K,L]=\int_{\mathcal D_\Lambda}\!D\varphi\,
\exp\!\left(i\Sigma[\varphi,K,L]+i\int d^4x\,J_A\varphi^A\right),
\qquad W=-i\log Z.
\tag{3}
\]

Assume boundary terms vanish, the integration domain is preserved, and the regulated action satisfies `sΣ=0`. Under the left-parameter substitution `q′^A=q^A+θ s q^A`, the action contributes no variation. Since `J_A q^A` is source-left, its change is

\[
J_A(q^A+\theta s q^A)-J_Aq^A
=(-1)^{\epsilon_A}\theta J_Asq^A,
\]

because moving the odd parameter past `J_A` contributes `(-1)^εA`. Thus the integrand changes by `iθ(-1)^εA J_A s q^A`. Invariance of the integral, the unit Berezinian, and independence of the odd generator θ imply

\[
\sum_A(-1)^{\epsilon_A}\int d^4x\,J_A(x)\langle s\varphi^A(x)\rangle=0.
\tag{4}
\]

This is the connected Ward identity; no use of a continuum or renormalized limit has been made.

For a source-left term `K_A s phi^A`, the left derivative with respect to `K_A` gives `s phi^A` with no extra sign. The same holds for `L^a s c^a`, since `L^a` is even. Differentiating `W=-i log Z` therefore gives

\[
\frac{\delta_L W}{\delta K_{W\mu}^a}=\langle sW^{a\mu}\rangle,
\quad
\frac{\delta_L W}{\delta K_\Phi}=\langle s\Phi\rangle,
\quad
\frac{\delta_L W}{\delta K_{\Phi^\dagger}}=\langle s\Phi^\dagger\rangle,
\quad
\frac{\delta_L W}{\delta L^a}=\langle sc^a\rangle.
\tag{5}
\]

Now set `phi^A=delta_L W/delta J_A` and define the graded Legendre transform with the source-left pairing, `Gamma=W-integral J_A phi^A`. Its differential is `delta Gamma=-integral J_A delta phi^A`. Expressing a variation with the field increment on the left, `delta Gamma=integral delta phi^A (delta_L Gamma/delta phi^A)`, gives

\[
J_A=-(-1)^{\epsilon_A}\frac{\delta_L\Gamma}{\delta\phi^A}.
\tag{6}
\]

For even `phi^A`, this is `J_A=-Gamma_phi`; for odd `phi^A`, the differential term `-J_A delta phi^A` reorders to `+delta phi^A J_A`, so `J_A=+Gamma_phi`. Inserting (6) in (4) makes every field term `-Gamma_phi <s phi>`. For the nonlinear variations, use (5); for the nonminimal pair use `s bar c^a=b^a`, `s b^a=0`, and identify `<b^a>` with the classical field `b^a` by the Legendre definition. Reorder only even factors (`delta_L Gamma/delta L^a` is even); multiplying the zero identity by -1 yields

\[
\mathcal S(\Gamma)=\int d^4x\left[
\frac{\delta_L\Gamma}{\delta K_{W\mu}^a}\frac{\delta_L\Gamma}{\delta W^{a\mu}}
+\frac{\delta_L\Gamma}{\delta K_\Phi}\frac{\delta_L\Gamma}{\delta\Phi}
+\frac{\delta_L\Gamma}{\delta K_{\Phi^\dagger}}\frac{\delta_L\Gamma}{\delta\Phi^\dagger}
+\frac{\delta_L\Gamma}{\delta L^a}\frac{\delta_L\Gamma}{\delta c^a}
+b^a\frac{\delta_L\Gamma}{\delta\bar c^a}\right]=0.
\tag{7}
\]

The order of odd factors is the C61 order. The derivation can be performed with finitely many modes; the formal perturbative Legendre transform requires the connected two-point kernels to be invertible. This identity is conditional on an exactly invariant finite regulator and does not establish that B12's forest prescription is equivalent to such a regulator.
## Why this is not the QAP

Equation (7) follows from an exactly invariant finite-regulator integral. The QAP needed for C61-R11 is a different statement: when regularization/subtraction breaks the Slavnov identity, the first nonzero renormalized breaking must be a local insertion of bounded dimension. Neither the zero Jacobian above nor fixed-cutoff Taylor locality proves that assertion for B12's forest scheme. The global source-momentum bound, source-insertion locality corollary, B12 graph convergence, and this finite-regulator Ward identity are separate ingredients; a theorem connecting them to a local QAP and then to the source-extended cohomology classification remains open.

## Verification checklist

- The finite Berezinian formula and the vanishing color/component traces are explicit.
- The source-left BRST sign in the Ward variation is recorded for both even and odd fields.
- K/L derivatives generate the corresponding BRST variations; the antighost contributes `b Gamma_bar-c`.
- The graded Legendre signs are stated for the odd ghost and antighost sources.
- No QAP, B12-preserving regulator, scheme equivalence, anomaly classification, or all-orders restoration is inferred.
