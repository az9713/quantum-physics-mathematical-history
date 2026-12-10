# C57-S01 proof ledger

Status: author derivation complete; independent review pending on HTML SHA-256 `d3f3dc2d53ecc47a7dd011b6ad67215b57ef3a15e6892e42fe2fcd29fc5c1d3b`. Scope is the three representations actually used in C57: the singlet, baryon/meson octet, and baryon decuplet.

## S01-P1 — Irreducible trace-free symmetric tensors

Let (V=ℂ³). Identify (P_{p,q}=Sym^pV ⊗ Sym^qbar  V) with polynomials of bidegree ((p,q)) in (x_i,y_i). Define (C=sum_i∂_{x_i}∂_{y_i}), and (r=sum_i x_i y_i). In the Fischer inner product (C^*) is multiplication by (r), which is injective because the polynomial ring has no zero divisors. Thus (C) is onto; if (p=0) or (q=0), define its target to be zero. Hence

\[
dimker C=choose{p+2}{2}choose{q+2}{2}-choose{p+1}{2}choose{q+1}{2}
=frac{(p+1)(q+1)(p+q+2)}2.
\]

For irreducibility, the positive-root operators on this polynomial model are (E_{12}=x_1∂_{x_2}-y_2∂_{y_1}), (E_{13}=x_1∂_{x_3}-y_3∂_{y_1}), and (E_{23}=x_2∂_{x_3}-y_3∂_{y_2}). Their exponentials preserve (x_1,y_3,r). On (x_1y_3≠0), apply (E_{12}) to set (x_2=0), (E_{13}) to set (x_3=0), then (E_{23}) to set (y_2=0); the last action leaves (x_3) fixed because (x_2=0). The slice is ((x_1,0,0;r/x_1,0,y_3)), with (x_1,y_3≠0) and arbitrary (r). So the invariants are determined by a Laurent polynomial in (x_1), polynomial in (y_3,r), and the three slice coordinates are algebraically independent.

A bidegree-((p,q)) highest polynomial must therefore have the form (sum_{k=0}^q c_k x_1^{p-k}y_3^{q-k}r^k). If its largest nonzero index (k) exceeded (p), multiply by (x_1^{k-p}) and set (x_1=0). The result must vanish because it is divisible by (x_1), but its surviving term is (c_k y_3^{q-k}(x_2y_2+x_3y_3)^k≠0), a contradiction. Thus (0≤ k≤min(p,q)), and these monomials form the highest-vector space.

For any bihomogeneous (f) of degrees ((a,b)), direct product differentiation gives (C(rf)=(3+a+b)f+rCf). With (g=x_1^a y_3^b), (Cg=0); iterating the product identity gives (C(r^kg)=k(3+a+b+k-1)r^{k-1}g). Substituting (a=p-k,b=q-k) shows

\[
C(x_1^{p-k}y_3^{q-k}r^k)=k(p+q-k+2)x_1^{p-k}y_3^{q-k}r^{k-1}.
\]

Only (k=0) is in (ker C), so the harmonic kernel has one highest line, (x_1^p y_3^q), with Dynkin labels ((p,q)). Haar-averaging gives an invariant inner product for finite-dimensional (SU(3)) representations and invariant orthogonal complements. In every nonzero summand a maximal eigenvector of (H=diag(1,0,-1)) is killed by (E_{12},E_{23}), since ([H,E_{12}]=E_{12}), ([H,E_{23}]=E_{23}); it is also killed by (E_{13}=[E_{12},E_{23}]). Thus each irreducible summand of the kernel would contribute a highest line. The unique such line proves (mathcal H_{p,q}=ker C) irreducible without importing a highest-weight classification theorem.

Orthogonality of (ker C) to (imageC^*=rP_{p-1,q-1}) yields (P_{p,q}=mathcal H_{p,q}⊕ rP_{p-1,q-1}), with negative bidegrees defined as zero. For (p=q=n), dimensions ((n+1)^3) give (6⊗overline 6=27⊕8⊕1) and (bar {10}⊗10=64⊕27⊕8⊕1).

## S01-P2 — The (8⊗8) and exchange sectors

Use C57's already proved (3⊗overline 3=1⊕8) and (3^{⊗3}=10⊕8⊕8⊕1); the supplement does not restate their proof. The exchange projectors give (3⊗3=Sym^2V⊕Λ^2V). By P1, (Sym^2V=mathcal H_{2,0}=6) is irreducible. The epsilon contraction (u∧ v↦ε(·,u,v)) is an equivariant isomorphism (Lambda^2V≅overline 3).

Inside (V^{⊗3}), the antisymmetric-first-pair sector is (Lambda^2V⊗ V≅overline 3⊗3=1⊕8). Complete reducibility and subtraction from C57's full triple decomposition leave the symmetric-first-pair sector (6⊗3=10⊕8). Complex conjugation gives (bar 3⊗overline 6=overline {10}⊕8).

Regroup ((3⊗overline 3)^{⊗2}) in two ways. One gives ((1⊕8)^{⊗2}); the other gives ((6⊕overline 3)⊗(overline 6⊕3)). Substituting the just-proved products and the P1 trace decompositions, then canceling common irreducible multiplicities, gives

\[
8⊗8=1⊕8_s⊕8_a⊕10⊕overline {10}⊕27.
\]

The singlet is in (Sym^2 8) because the invariant trace pairing (trace(AB)) is symmetric. The explicit maps (D_X(B)=XB+BX-2/3tr(XB)I) and (F_X(B)=[X,B]) are symmetric and antisymmetric under exchange of the two octet inputs, respectively, so one octet is in each sector. The sector dimensions are 36 and 28. After its octet, (Lambda^2 8) has dimension 20; among the remaining irreps in the full product, only (10⊕overline {10}) fits, leaving 27 in (Sym^2 8). Thus (Sym^2 8=1⊕8_s⊕27) and (Lambda^2 8=8_a⊕10⊕overline {10}).

## S01-P3 — Wigner–Eckart count and explicit bases

A linear covariant octet operator on (R) is an intertwiner (8→End(R)=R⊗overline  R). Since (8≅overline 8), tensor adjunction gives (Hom_{SU(3)}(8,R⊗overline  R)≅Hom_{SU(3)}(R,8⊗ R)). Complete reducibility follows by averaging over compact (SU(3)). Schur's lemma follows because a nonzero intertwiner between irreducibles has invariant kernel and image, while an endomorphism of a complex irreducible has an eigenvalue and therefore an invariant eigenspace; it is scalar. Thus the number of operators is the multiplicity of (R) in (8⊗ R).

For (R=8), P2 gives multiplicity two. (D) and (F) are independent: take (X=diag(1,-1,0)). On (B=E_{12}), (D_X(B)=0) but (F_X(B)=2E_{12}); on (B=X), (F_X(B)=0) while (D_X(X)=2/3diag(1,1,-2)≠0). The upper bound two makes them a complete basis. With the Hilbert–Schmidt product, the operators (L_X-R_X) and the projected (L_X+R_X) are self-adjoint for Hermitian (X), so physical Hermitian coefficients are real.

For (R=10=Sym^3V), P1/P2 give one octet in (End(10)). The representation action (rho(X)=X^{(1)}+X^{(2)}+X^{(3)}) is a nonzero equivariant map, hence spans it. A singlet diagonal operator has no octet source, while singlet–octet mixing has one channel because (8⊗8) contains one singlet.

## S01-P4 — Strong mass patterns

For the octet, use the standard traceless baryon matrix basis and (X_8=diag(1,1,-2)/sqrt3). Direct entrywise evaluation gives (F_{X_8}=sqrt3Y) on the (N,Λ,Σ,Ξ) centroids and (D_{X_8}=frac2{sqrt3}(C-1)), (C=I(I+1)-Y^2/4). Thus the singlet plus the complete (D,F) basis has precisely the independent columns (1,Y,C), not merely a guessed ansatz. The four rows are ((1,1,1/2),(1,0,0),(1,0,2),(1,-1,1/2)). The minor on ((Λ,Σ,N)) is (-2), so rank is three. The unique left null vector is ((2,-3,-1,2)), giving (2M_N+2M_Ξ-3M_Λ-M_Σ=0).

For the decuplet, its unique octet map is the representation action. The physical hypercharge generator on each (3) is (Y_1=diag(1,1,-2)/3); summing over the symmetric three indices yields total (Y). The centroids are (M_0+cY) at (Y=(1,0,-1,-2)), rank two, with two independent second differences, equivalent to adjacent equal spacing.

Both claims require one isoscalar first-order octet spurion, exact strong isospin, and electromagnetism switched off. They are not exact QCD mass identities.

## S01-P5 — Electromagnetism, isospin, mixing and mesons

The order-(e^2) symmetric pair of charge spurions lies in (Sym^2 8=1⊕8_s⊕27). P2 endomorphism products give (1+2+1=4) octet-state coefficients and (1+1+1=3) decuplet coefficients. These counts do not imply relations for arbitrary independent source components.

For (Q=diag(2/3,-1/3,-1/3)), (Q_d=Q_s), so the fixed (Q⊗ Q) insertion commutes with U-spin. At leading (e^2) on the SU(3)-symmetric octet states, the U-spin multiplets are ((p,Σ^+)), ((n,Σ^0,Ξ^0)), and ((Σ^-,Ξ^-)); Schur's lemma gives equal diagonal shifts within each. Substitution yields the Coleman–Glashow charged combination zero. Mixed (e^2X_8) effects are higher order; no arbitrary (1⊕8⊕27) source is covered.

For strong isovector (X_3=diag(1,-1,0)), direct (D,F) entrywise action gives charge-state rows ((1,-1,0,0,-1,1)) and ((1,-1,2,-2,1,-1)) in order (p,n,Σ^+,Σ^-,Ξ^0,Ξ^-). The Coleman–Glashow coefficient vector ((1,-1,-1,1,1,-1)) annihilates both. On normalized (Lambda,Σ^0) diagonal matrices, (F_{X_3}=0) and (D_{X_3}(B_Λ)=2B_{Σ^0}/sqrt3), so the off-diagonal mass is (delta=2a_3/sqrt3). The exact (2×2) eigenvalues are ((M_Λ+M_{Σ^0})/2±sqrt{(Delta/2)^2+|δ|^2}). If (|δ|≪|Delta|), corrections are second order; at (Delta=0) they split at first order. The isospin trace of a rank-one diagonal shift vanishes, but an isoscalar EM contribution remains.

For a real pseudoscalar octet with a symmetric mass-squared operator and no singlet mixing, the antisymmetric commutator quadratic trace vanishes by cyclicity. The conditional mass-squared pattern is (m_π^2=A+2g,m_K^2=A+g/2,m_{η_8}^2=A), giving (m_π^2+3m_{η_8}^2=4m_K^2). This added model is not attributed to Gell-Mann's 1961 page, which explicitly cautions against the meson analogue. The physical neutral state may mix with a singlet.

## S01-P6 — Exact executed checks

`book/research/ch57-s01-check.py` uses `fractions.Fraction` Gaussian elimination to verify the (8⊗8) and (bar {10}⊗10) dimensions, trace-free dimensions (1,8,27,64), symmetric/exterior dimensions (36,28), octet and decuplet multiplicities, EM source counts, normalized (D,F) centroid columns, exact ranks and null vectors, conditional meson squared-mass relation, strong-isovector and U-spin cancellations. It generates desktop/mobile SVGs and writes `ch57-s01-computation.json`. These finite exact checks supplement but do not replace the analytic arguments above. Terra additionally checked highest vectors/contraction coefficients symbolically for (p,q≤4); that remains supplementary.
