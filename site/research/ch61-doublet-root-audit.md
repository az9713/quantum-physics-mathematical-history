# Direct audit of the nonminimal-pair reduction

Status: root mathematical audit, not a new independent-model review. No subagents used.

## Hypotheses and theorem

Let A be a supercommutative polynomial algebra of horizontal forms in jets of minimal fields and sources and pairs (u_I^a,v_I^a), where u is odd, v is even, and I is a symmetric derivative multi-index. Each polynomial uses finitely many jets. Set gh(u)=-1, gh(v)=0, dim(u_I)=dim(v_I)=2+|I|. Let s=s_min+s_D be an odd nilpotent derivation with s_D u_I=v_I, s_D v_I=0, s_min independent of these pairs, and [s,D_mu]=0. Work off shell; keep the auxiliary field. Use coefficientwise s,d conventions, so sd=ds, and impose relative equations s a+d j=0. Do not identify this pre-gauge differential with the source-dependent gauge-fixed differential before proving a chain isomorphism.

Inclusion of the pair-independent subalgebra A_min induces an isomorphism on H(s|d), also with density/current engineering-dimension bounds (4,3).

## Proof without a finite-jet truncation

Define h=sum u_I partial/partial v_I and N=sum(u_I partial_L/partial u_I+v_I partial/partial v_I). The sums are locally finite operators on A. Both h and s are odd. Their anticommutator is an even derivation: expanding (sh+hs)(fg) by both graded product rules cancels the two cross terms, leaving (sh+hs)(f)g+f(sh+hs)(g).

On u_I, sh(u_I)+hs(u_I)=h(v_I)=u_I. On v_I it is s(u_I)=v_I. On each minimal generator it is zero, since its s-image is pair-independent. Thus {s,h}=N on all polynomials. It also follows on generators that s preserves pair number, hence [s,N]=0.

Total differentiation sends u_I to u_(I+mu), v_I to v_(I+mu), and a minimal jet to the next minimal jet. On u_I, [h,D_mu]u_I=0; on v_I, h(v_(I+mu))-D_mu(u_I)=0; on minimal jets it vanishes. A commutator of derivations is a derivation, so [h,D_mu]=0 everywhere. Similarly [N,D_mu]=0. This argument takes place in the full jet algebra: truncating away the highest jet would not justify it.

Write a=sum_n a_n, j=sum_n j_n in homogeneous pair number. These are finite sums. Since s and d preserve N, s a_n+d j_n=0. For n>0:

    n a_n = (sh+hs)a_n
          = s(h a_n)+h(-d j_n)
          = s(h a_n)-d(h j_n).

Hence a_n=s r_n+d t_n, with r_n=h a_n/n and t_n=-h j_n/n. Summing proves every class has representative a_0 in A_min. For injectivity, if a_0=s r+d t in A, projection P_0 onto pair number zero commutes with s and d, giving a_0=s(P_0 r)+d(P_0 t) already in A_min. This proves both directions.

The replacement v_I -> u_I preserves engineering dimension and form degree and lowers ghost number by one. Therefore r has the same dimension bound as a and ghost number gh(a)-1; t has the same bound as j and ghost number gh(j)-1. If a is a dimension-at-most-four density and j a dimension-at-most-three current, the primitives obey those same respective bounds. h is Lorentz-equivariant and color-equivariant when the pairs transform in identical representations, since it contracts their identical jet/color indices.

For Chapter 61's symmetric bookkeeping, dim_sym=dim_coh+gh. Consequently a ghost-one breaking of cohomological dimension <=4 may have symmetric dimension <=5; its h-primitive has ghost zero and symmetric dimension <=4. Imposing symmetric dimension <=4 on the breaking would wrongly exclude permitted terms.

## Corrections to the pending canonical-map draft

The pending note ch61-gauge-fixed-bridge-luna-proof.md defines the pullback by

    T(q*_old)=q*_new-Psi_,q.

Its section 3, item 2, incorrectly said "plus". Change that word to "minus"; the displayed inverse relation q*_new=T(q*_old+Psi_,q) then agrees with the definition. This is a real sign inconsistency in the prose, even though the inverse relation itself was correct.

There is a second verification issue: a generating-functional derivative convention must be checked on odd canonical coordinates explicitly, not inferred from the even-field calculation. The proposed transformation is more safely specified as the pullback above and checked using the declared odd bracket. The full bridge remains a candidate until its anticanonical property, generator-by-generator differential transport and restricted source algebra have been checked. The doublet proof here establishes only the pre-gauge reduction, not that missing transport.

## Check boundary

ch61-doublet-root-check.py exhausts a finite exterior-polynomial basis for two doublets and a minimal odd spectator. It checks nilpotency, the anticommutator, the Euler count, the contracting identity, and ghost/dimension bounds. It is a regression check on signs, not a proof for arbitrary jets or the interacting differential. The all-jet proof above supplies that argument.

Quantum locality/QAP, graph-product extension estimates, prescription equivalence, global anomalies and all-orders restoration are not consequences of this lemma.
