# From the master identity to order-by-order restoration

Direct author derivation. This closes the formal consistency and induction steps after the analytic insertion and finite local-complex hypotheses have been matched. It does not assert that the B12 forest prescription satisfies those hypotheses.

## 1. The exact consistency identity

Work in the full pre-gauge canonical algebra, including the nonminimal pair, with odd antibracket ( , ). Gamma has even parity and ghost number zero. Define

    D(Gamma)=(Gamma,Gamma)/2,   B_Gamma F=(Gamma,F).

The antibracket has parity one. Its graded Jacobi identity in cyclic form has coefficient (-1)^((|F|+1)(|H|+1)) on (F,(G,H)). Setting F=G=H=Gamma makes all three coefficients -1 and all three nested brackets identical. Over a characteristic-zero field this yields

    (Gamma,(Gamma,Gamma))=0,
    B_Gamma D(Gamma)=0.

For completeness, Jacobi with two equal even Hamiltonians also gives 2 B_Gamma^2 F=((Gamma,Gamma),F): expand (Gamma,(Gamma,F)) by the derivation form of Jacobi. The second nested bracket appears with a minus sign on the right, and moving it to the left gives the factor two. Therefore B_Sigma^2=0 when (Sigma,Sigma)=0. The canonical transport previously proved carries both equalities to the gauge-fixed reduced functional with its explicit b Gamma_bar-c term; it is not permissible to delete that term first.

Write Gamma=Sigma+sum_(k>=1) hbar^k Gamma_k. Suppose D(Gamma)=hbar^n Delta_n+O(hbar^(n+1)), n>=1. Substituting into the exact consistency identity gives

    0=hbar^n B_Sigma Delta_n+O(hbar^(n+1)).

Every correction to B_Sigma has at least one extra hbar; all lower coefficients of D are zero. Hence B_Sigma Delta_n=0. No claim that B_Gamma is nilpotent at a broken quantum action was needed.

## 2. Which complex contains Delta_n?

The hypothesis needed here is a LOCAL, Lorentz-covariant, ordinary-source-independent first insertion of ghost number one and cohomological degree at most four, in the stated coefficient algebra. The graded Ward/Legendre calculation and proper-insertion triangularity show why a first local Ward insertion has precisely this role. Formal inversion alone does not prove locality.

The auxiliary equation and antighost identity imply

    Gamma = integral(b F+xi b^2/2)
                + Gamma_hat(phi,c,hat-K,L).

Undoing the gauge-fermion canonical map gives Gamma_hat plus the decoupled nonminimal term. Its master defect is therefore the transport of a MINIMAL defect, with no b or antighost dependence in the old coordinates. Thus delta_n=T^(-1)Delta_n is a cocycle in the same minimal algebra, provided the analytic degree and coefficient restrictions match those of that algebra.

The finite-complex certificate used in this chapter has this precise domain: the scalar-only SU(2) model, fixed g!=0, polynomial field and jet dependence, no inverse fields/momenta, dimension-four local densities modulo polynomial total derivatives, and the stated nonnegative parameter grading. It is not a classification of arbitrary nonlocal functionals or an inverse-mass effective field theory.

Its assembly does not require a new infinite-dimensional cohomology assertion. Let F be the source-free relative complex, A the minimal-source complex and Q=A/F. A-cocycles project to Q-cocycles. The stored source matrices supply H^0(Q)=H^1(Q)=0. Subtracting a lifted source primitive reduces every degree-zero or degree-one A-cocycle to F. Since H^1(F)=0, every ghost-one A-cocycle is exact. At ghost zero, field-only classes can additionally be killed by the connecting map from H^(-1)(Q). The explicit connecting witness is

    K - lambda rho^2 + lambda v^2 rho.

Its K coefficient is the unit 1; eliminating K requires no inverse lambda. The resulting H^0(A) basis is Fmunu^2, rho^2, v^2 rho, v^4. These finite inputs, their matrices and independently reviewed predecessor certificates are in ch61-combined-finite-cohomology-terra-work.md and the two combined-cohomology review files. The assembly above explains their use; it is not a replacement for those explicit basis/witness calculations.

## 3. Removing the first breaking

By H^1(A)=0 choose a local minimal C_n of ghost number zero with delta_n=s_min C_n modulo a divergence. Put X_n=T C_n. The auxiliary proof shows X_n is b-independent and depends on the antighost only through hat-K. Subtract hbar^n X_n from Gamma. The quadratic master functional expands EXACTLY as

    D(Gamma-hbar^n X_n)
      =D(Gamma)-hbar^n (Gamma,X_n)
                    +hbar^(2n) (X_n,X_n)/2.

Because Gamma=Sigma+O(hbar), the order-n change is -hbar^n B_Sigma X_n=-hbar^n Delta_n. Since 2n>=n+1, the last term affects only a later order. Thus the corrected identity vanishes through order n. The linear auxiliary and antighost equations are preserved because their homogeneous operators annihilate X_n.

Starting with the classical solution, repeat for n=1,2,... . At every finite loop order only finitely many previous operations enter. This is an induction in the hbar-adic topology, not convergence in a numerical coupling and not a construction of a nonperturbative measure.

## 4. Stability and finite redefinitions

Two restorations at order n differ by a local B_Sigma-closed ghost-zero functional Y_n. Transport to the minimal algebra and use the four H^0 representatives just listed. In connection coordinates A=gW, C=gc, with independent parameters g,lambda,mu^2,Lambda_vac, the invariant part is

    a_F F(A)^2 + a_4 rho^2 + a_m v^2 rho + a_0 v^4.

The parameter variations derived in the parameter note are delta g=2g^3 a_F, delta lambda=-4a_4, delta mu^2=2v^2 a_m and delta Lambda_vac=-v^4 a_0. Their first-order action variation is exactly this invariant part. The remainder is B_Sigma R with R odd of ghost number -1. With X_R=(R, .), the generator -R changes Sigma by +B_Sigma R because (R,Sigma)=-(Sigma,R).

The formal exponential of this Hamiltonian derivation is canonical. Indeed, differentiating

    (exp(t X_R)F,exp(t X_R)G)

in t and using Jacobi gives X_R applied to that same bracket, with the same initial value (F,G); coefficientwise uniqueness of the power series in t gives exp(t X_R)(F,G). Locality holds at each coefficient: functional derivatives of local densities are finite jet expressions, their bracket integrates a local density, and repeated brackets remain local. Ghost number and the stated local power-counting space are preserved by choosing a generator in the corresponding bounded space.

These infinitesimal parameter changes and canonical maps are composed order by order. Their products and higher Taylor terms enter later loop coefficients, where the same induction applies. This proves formal stability under the hypotheses, without claiming that an arbitrary canonical map preserves a chosen linear gauge. Compatibility in this construction comes from selecting the transported MINIMAL primitive, as proved above.

## 5. The remaining analytic boundary

The preceding algebra is a complete CONDITIONAL restoration/stability proof. The local causal kernel and Ward notes supply significant parts of its analytic premise in a selected flat-space prescription. To assert the chapter's B12 all-orders theorem, one must additionally establish all of the following in that actual prescription: the common nonlinear Ward identity with all auxiliary normalizations; passage from localized interactions to the constant-coupling effective action being claimed; the precise mass/parameter coefficient class; and equality or a proved local change of prescription relating it to B12's proper-time forest amplitudes.

A fixed-graph convergence estimate does not imply any of these identifications. For a concrete coefficient-space test, rho has dimension two and v has dimension one, so rho^3/v^2 has dimension four and ghost number zero. It is a local gauge-invariant polynomial in fields at fixed v!=0, but is excluded by the finite certificate's prohibition of inverse parameters. Therefore an engineering-dimension bound by itself does NOT prove membership in that certificate's space. A normalization controlling mass/parameter dependence is essential; one cannot silently admit inverse masses and still reuse the enumeration unchanged. This example is a test of the domain, not an unproved assertion that this particular density is a new nontrivial relative class.

Neither the Jacobi identity, a finite cohomology rank calculation nor the successful source-sign checks supply those identifications. The absence of chiral fermions in this selected model also means that this proof is not a theorem about global anomalies in chiral SU(2) theories.
