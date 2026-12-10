# Cone-support convolution decay: source-led working proof

This lemma is stated and proved in Epstein–Glaser 1973, printed pp.263–264, as a lemma of Hepp. The author visually inspected p.263; the following is an independent modern cutoff proof, not a transcription of their proof. Let C⊂R^n be an open cone, F⊂R^n a closed cone with F\{0}⊂C, T a tempered distribution vanishing on C (equivalently supp T⊂C^c), and φ a Schwartz function. Then T*φ is smooth and every derivative is rapidly decreasing in F: for each derivative multiindex β and integer K≥0, `sup_(x∈F)(1+|x|)^K |∂^β(T*φ)(x)|<∞`.

Proof: the compact set F∩S^(n−1) lies inside C. If F={0}, the result is immediate; otherwise its positive Euclidean distance from the closed set C^c, together with conic homogeneity, gives a number a>0 such that the Euclidean ball B(x,2a|x|) lies in C for every nonzero x∈F. Choose η∈C_c^∞, η=1 on B(0,a), supp η⊂B(0,2a), and define η_x(y)=η((y−x)/|x|). Then `η_x(y) ∂^βφ(x−y)` is Schwartz and supported in C, so T annihilates it. For |x|≥1,

`∂^β(T*φ)(x)=T_y{[1−η_x(y)] ∂^βφ(x−y)}`.

Temperedness gives constants C,N such that `|T(ψ)|≤C sum_|α|≤N sup_y (1+|y|)^N |∂_y^αψ(y)|`. Derivatives of η_x are bounded uniformly in x for |x|≥1, and where `1−η_x` or its derivatives are nonzero, |x−y|≥a|x|. The inequality `(1+|y|)^N≤(1+|x|)^N(1+|x−y|)^N` and Schwartz estimates with arbitrarily large M give

`|∂^β(T*φ)(x)| ≤ C_(β,M)(1+|x|)^N(1+a|x|)^(N−M)`.

Choose M>2N+K. Smoothness of T*φ follows from the usual continuous translation/differentiation of Schwartz test functions; on bounded portions of F continuity supplies the remaining finite bound. The cone hypothesis is needed: if F reaches a direction outside C, T can have support arbitrarily near the corresponding large x and no rapid decay follows. This is a support/convolution theorem, not a proof of forest sector bounds, causal splitting, QAP or BRST.
