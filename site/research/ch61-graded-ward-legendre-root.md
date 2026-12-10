# Graded source Ward identity and the proper Slavnov functional

Root derivation. This establishes the algebraic Ward-to-Legendre signs and states precisely the analytic locality input. It is not itself a proof of the quantum action principle.

## 1. Source and derivative conventions

Let the integration fields q^A have parity ε_A, ordinary sources J_A have parity ε_A, and nonlinear-variation sources K_A have parity ε_A+1. Put every source on the left. Use left variations δF=δz F_L,z and the Chapter 61 right/left derivative conversion. Write the ordinary-source term as J_A q^A and the BRST-source term K_A Q^A(q), with |Q^A|=ε_A+1. Define W=(hbar/i)log Z, φ^A=W_L,J_A, and

    Gamma(φ,K)=W(J,K)-∫J_A φ^A .

All quantities are off-shell formal series about a nondegenerate free Gaussian. The inverse J=J(φ,K) is the formal Legendre inverse; one does not assume an exact nonperturbative path measure.

At fixed K,

    δGamma=δJ_A W_L,J_A-δJ_A φ^A-J_A δφ^A
           =-J_A δφ^A
           =-(-1)^ε_A δφ^A J_A.

Thus Gamma_L,φ^A=-(-1)^ε_A J_A. At fixed φ, the same cancellation gives Gamma_L,K_A=W_L,K_A. The derivative with respect to K inserts Q^A, including its chosen composite-operator renormalization.

## 2. Sign of the ordinary-source Ward term

Let θ be an external odd parameter on the left, and vary q^A by δq^A=θ Q^A while J,K stay fixed. The coefficient of θ in δ(J_A q^A) is

    (-1)^ε_A J_A Q^A.

This follows from moving θ past the source J_A. Reordering J_A past Q^A introduces no further sign, since ε_A(ε_A+1) is even. Therefore

    (-1)^ε_A J_A W_L,K_A
       =-Gamma_L,K_A Gamma_L,φ^A.

The order on the right is the chapter's source-left Slavnov order.

For an even field, Gamma_φ=-J and the Ward term is J Gamma_K.
For an odd ghost c, Gamma_c=+J_c and the Ward term is -J_c Gamma_L.
For the odd antighost u, Q^u=b and the Ward term is -J_u b=-b Gamma_u.
The auxiliary field b has Q^b=0 and supplies no ordinary-source term.

Summing gives the negative of

    S(Gamma)=∫[Gamma_KW Gamma_W+Gamma_Kφ Gamma_φ
                +Gamma_Kφ† Gamma_φ†+Gamma_L Gamma_c+b Gamma_u].

This is an algebraic equality, not a bosonic Legendre formula applied to odd variables by analogy.

## 3. How a local Ward insertion enters

Suppose a renormalized Ward construction in one specified prescription has proved

    sum_A (-1)^ε_A J_A W_KA + <A>_(J,K) = 0,

where A is a ghost-one local functional and <A> is its normalized connected one-insertion expectation. For odd A introduce an odd external source η on the left, so ηA is even. Define Z(J,K,η) using that local insertion and the same prescription. Differentiating W on the left in η at zero gives <A>. The Legendre cancellation at fixed φ applies to η as it did to K:

    Gamma_L,η|_(η=0)=W_L,η|_(η=0)=<A>_(J(φ,K),K).

The left member is the proper one-insertion map Gamma_V(A): differentiating the effective action with respect to the insertion source marks one vertex in each proper graph. Consequently the Ward identity becomes

    S(Gamma)=Gamma_V(A).

The formal triangularity lemma in ch61-proper-insertion-triangular-root.md then shows that if S(Gamma) vanishes below loop order r, its first order-r coefficient equals A_r. No separate lower-order vanishing assumption for each component anomaly map is needed.

## 4. The analytic premise must not be hidden

The premise above is stronger than merely defining A as the inverse proper-insertion image of S(Gamma). The inverse exists formally, but it need not map an arbitrary nonlocal breaking to a local functional. Locality must be proved from the renormalized Ward construction.

Likewise, adding arbitrary ordinary sources J to an interaction and citing locality of a general MWI anomaly does not automatically prove that the local insertion is independent of J. That independence needs the normalization of linear-field insertions and their contact identities. Otherwise a local polynomial in J becomes nonlocal after substituting J(φ,K), defeating the intended argument.

The candidate causal proof must therefore verify:

1. the linear-field insertion rule for every relevant component and derivative;
2. the resulting equation-of-motion contacts, with ghost signs;
3. the cancellation of linear-J contributions in the recursive combined anomaly;
4. preservation of those normalizations by the distribution extensions;
5. locality, covariance and the degree bound of the remaining J-independent insertion.

The sign derivation in sections 1–3 is complete under its stated formal Legendre and Ward assumptions. It does not prove items 1–5. This distinction prevents a circular QAP argument.
