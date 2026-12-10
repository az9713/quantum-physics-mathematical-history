# Independent review: C61 finite combined source/field cohomology

## Verdict and exact bytes

**Bounded mathematics PASS** for Terra’s minimal source/field assembly candidate at `book/research/ch61-combined-finite-cohomology-terra-work.md`, SHA-256 `ca40264159a29858a71bd1ee55049b28196239c7a9976f0bb792215aafdbd0b0`.

The candidate is preserved in `book/research/ch61-combined-terra-freeze-ca40-v2/`; its 14-file freeze manifest is SHA-256 `e39e48891a3e21910d6dcff95840792aa996afc6c2e7f664e2c44ef6ee5c21e`. I independently checked all 14 snapshot hashes; they match, with unique snapshot names. The source prerequisite note is the clarified translation-invariant successor `ch61-antifield-finite-basis-luna-work.md`, SHA-256 `a1f753aba43b0c720a3a8b2466c7f4bac7e68d900eeecf6cc09ad8396ad4f34a`.

## Scope of the pass

This pass accepts the finite relative-complex assembly for the translation-invariant, proper-Lorentz/SU(2)-invariant local polynomial subcomplex of the four-dimensional scalar-only SU(2) model, at dimension four and ghost numbers zero and one. The coefficient ring is the normalized fixed-nonzero-coupling theory, polynomial in nonnegative powers of \(\lambda\), with \(v\) retained as an explicit dimension-one parameter token; no inverse \(\lambda\), \(v\), field, or momentum is used. The nonminimal sector and gauge-fixed reduced complex are outside this result. Applying it there remains conditional on a separately established canonical-shift/nonminimal-doublet bridge.

The result assumes a separately justified Lorentz-covariant Euclidean regulator/subtraction when used for perturbative breakings. It says nothing about arbitrary noncovariant breakings. The exceptional point \(g=0\), global anomalies, QAP/locality of quantum breakings, forest subtraction, and all-orders counterterm restoration are not proved.

## Checks performed

I checked the bounded source basis and source-left differential against the exact basis and map certificates. The independent Terra report is `book/reviews/ch61-antifield-terra-review.md`, SHA-256 `e03e39bcba6000827f31c9607719398f337e09279de42b290a79dd7e63c1234c`; it transfers its source-sector PASS to the no-explicit-coordinate successor. I independently recomputed the source matrices' ranks \((2,6,1)\), their successive zero products, the source-current divergence ranks \((1,1)\), and the required divergence compatibility.

For the source quotient, I recomputed the relative ghost-zero and ghost-one kernels and verified that every projected density column lies in the exact denominator span. Thus the source-part quotient has \(H^0(Q)=H^1(Q)=0\) in the stated finite complex. The explicit primitive witnesses and exact source-s-image expansions are bound to the source basis and s-map hashes in the freeze.

For the connecting map, I independently formed \(\ker[M_{-1}\ D_0]\) from the complete six-column source density basis and one source current. Its dimension is four, and the source-current coordinate vanishes on all four basis vectors. I combined their full source-s images and reconstructed each component polynomial exactly in the candidate's complete field-density/current columns. In every case the source-containing terms cancel. Three images are field divergences; the remaining image is
\[
K-\lambda\rho^2+\lambda v^2\rho,
\qquad \rho=\sum_i\phi_i^2,\quad K=\sum_{\mu,i}(D_\mu\phi_i)^2.
\]
All displayed coordinates are polynomials in \(\lambda\) and \(v\). The coefficient of \(K\) is the unit one, so the relation does not rely on dividing by \(\lambda\). The field/current reconstruction has exact zero component residual.

The field-only prerequisite is independently reviewed at freeze manifest `80f75dd46e63fb9020cc28810e6cb73c690bc6120082b480ed3762af04bd3c9c`; report `book/reviews/ch61-field-only-luna-review.md` is SHA-256 `a3f96cd64e0c47939239bc6d08ec2599d9993fe568ab496e5593dd540400d76a`. In the stated grading it gives \(H^0(F)\) generated over \(\mathbb Q[\lambda]\) by \(F^2,K,\rho^2,v^2\rho,v^4\), and \(H^1(F)=0\). The gauge-invariant density \(F\wedge F\) is locally a divergence because gauge-variant polynomial Chern–Simons currents are allowed.

I checked the action/source rescaling used to normalize any fixed \(g\ne0\): \(W'=gW\), \(\phi'=g\phi\), \(c'=gc\), \(v'=gv\), \(\lambda'=\lambda/g^2\), \(K'_W=gK_W\), \(K'_\phi=gK_\phi\), \(L'=gL\), and \(\Sigma'=g^2\Sigma\). The field terms and source terms then have the normalized coefficients, and the coefficient-left source differential intertwines on fields and minimal sources. The exact algebraic normalization script passes. This uses a fixed nonzero coupling and does not extend to \(g=0\).

## Assembly conclusion

The field-only complex \(F\) is an \(s\)-stable subcomplex of the minimal complex \(A\); the quotient \(Q=A/F\) is the source-count-preserving part. Since \(d\) preserves source count and \(s\) either preserves it or lowers it by one, this is a short exact sequence of the finite relative complexes. The long exact sequence gives \(H^1(A)=0\) from \(H^1(F)=H^1(Q)=0\). At ghost number zero, the source \(\mathrm{gh}=-1\) connecting image is generated by the single relation above. Because its coefficient on \(K\) is one, the quotient of the field-only \(H^0\) is free over \(\mathbb Q[\lambda]\), generated by \(F^2,\rho^2,v^2\rho,v^4\). This remains valid at \(\lambda=0\) and uses no inverse coupling in the scalar potential.

This is a bounded mathematical result for the specified minimal, translation-invariant polynomial complex. It is not a full C61 or all-orders theorem, and it does not transfer to the gauge-fixed/nonminimal complex until the separately stated bridge is proved and reviewed.
