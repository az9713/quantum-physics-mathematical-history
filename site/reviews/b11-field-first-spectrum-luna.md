# Independent review: field-first derivation of joint spectral support

## Reviewed candidate

- Note: book/research/b11-field-first-spectrum-terra-work.md
- Exact SHA-256 audited: 70b0ace8ccdf1dd367fdc53c9781e97bd0051951aac080777b2976a5e9ed9d0d
- Scope: derive the ordered relative-momentum support of field-first Wightman functions from positive-energy translations and an explicit Hilbert-valued product regularity hypothesis.

## Bounded result

No substantive mathematical defect was found in the support derivation. The proof correctly avoids evaluating unbounded fields at fixed points and does not assume that spectral projections preserve the common domain. The exact candidate's matrix-coefficient sign is correct **with the convention that Hilbert inner products are conjugate-linear in the first slot and linear in the second**. That convention is used by the adjacent B11 GNS form W(F*G), but should be stated explicitly in this standalone note; otherwise the sign of the Fourier support inferred from <A,U(a)B> is ambiguous. The author added that one-sentence convention in a preserved successor, and the exact delta has been checked below.

## Independent derivation and checks

1. **Translation reduction.** The coordinate map (x1,...,xn) -> (s=xn, xi_j=xj-x(j+1)) is invertible with unit absolute Jacobian. Common-translation invariance gives zero distributional derivatives in s, hence a unique translation-reduced tempered distribution wn(xi) with the common coordinate represented by Lebesgue measure. The n=1 case is a constant one-point distribution.

2. **Domain-safe block vectors.** The stated Hilbert-valued temperedness of every ordered product, compatible with iterated products on simple tensors, supplies the block vectors after the anchor and internal relative variables are linearly changed. Since rho(u) h(xi_left) and rho(v) g(xi_right) are Schwartz kernels, no point-field restriction is involved. Reversing and taking adjoints in the bra, with the conjugate left kernel, reproduces the desired ordered Wightman labels. The common domain's adjoint identity suffices for these matrix elements; equality of operator-adjoint domains is not used.

3. **Junction sign.** The note explicitly sets U(a) phi(f) U(a)^-1 = phi(f_a) with f_a(x)=f(x-a). This shifts the right anchor to v+a. Therefore xi_j=x_j-x_(j+1)=u-v-a, while all internal relative coordinates of either block are unchanged. The matrix coefficient is

   M(a) = integral du dv rho(u) rho(v) w_hg(u-v-a).

   With w_hg(xi_j)=<T_hg(p), exp(-i p dot xi_j)>, the phase becomes exp(+i p dot a), matching U(a)=integral_C exp(+i p dot a) dE(p) under the stated inner-product convention. The spectral matrix coefficient is the Fourier transform of a finite complex measure supported in C.

4. **Gaussian normalization and multiplier.** Fourier transformation in a, using fhat(p)=integral exp(-i p dot x) f(x) dx, gives

   Mhat(p) = (2 pi)^4 rhohat(p) rhohat(-p) T_hg(p).

   The coefficient is (2 pi)^4 because the anchor difference is one four-dimensional variable. A real even Euclidean Gaussian has a smooth nowhere-zero Fourier transform even when paired with Minkowski p dot x; thus the product multiplier is smooth and nonzero on real momentum space. Dividing a compactly supported test chi in C-complement by that multiplier is legitimate and proves supp T_hg is contained in C.

5. **Joint support.** For any compact momentum-test support outside the closed product C^(n-1), every point has a product neighborhood with at least one coordinate factor disjoint from C. A finite partition of unity and smooth Fourier-series approximation inside slightly larger product boxes reduce the test to finite sums of tensor products, with coordinate cutoffs keeping the disjoint factor outside C. The one-junction result annihilates each tensor term; continuity passes to the limit. Expanding compact cutoffs then gives the Schwartz-test version. The proof uses arbitrary internal block tests h,g, which provide the required freedom in the other relative variables.

## Scope and remaining limits

The derived implication assumes a positive-energy joint translation spectrum, a common invariant domain, an adjoint identity on that domain, and the explicit Hilbert-valued tempered product regularity for every ordered field list. It does not derive these regularity assumptions from individual field temperedness, prove reconstruction for general models, or claim invariance of the common domain under spectral projections.

## Exact-hash transfer

The successor snapshot book/research/b11-field-first-spectrum-terra-62f8fe8e.md has SHA-256 62f8fe8ecb08f52ac5326311c27246bef75895e62e6d0fc6ad44bb4d22749be8. The preserved diff book/research/b11-field-first-spectrum-terra-62f8fe8e.diff contains exactly one inserted convention sentence. It does not change any hypotheses, equations, derivations, or scope. The bounded result above therefore transfers unchanged from the audited predecessor 70b0ace8ccdf1dd367fdc53c9781e97bd0051951aac080777b2976a5e9ed9d0d to this exact successor. No browser or source-page claim is involved.

## Integrated B11 HTML transfer

The held successor `book/research/b11-candidate-4a15cdec.html` has SHA-256 `4a15cdec5b1e465c30933ce314b7a7c119dcd2c6bbfb838b9af3385552946a54`; its preserved diff is `book/research/b11-4a15cdec-successor.diff` from the previously reviewed `f9289fa14647d6531bcd353bb7c8313f99d223962d1da60521a5f2191078dfc9`. The diff adds a B04 convention pointer, inserts §B11.3a, revises the scope sentence for the field-first argument, and adjusts the open-obligations paragraph. I independently checked the inserted proof's translation-reduction coordinates/Jacobian, smearing with Schwartz anchor kernels, covariance sign, Fourier multiplier `(2π)^4 ρhat(p)ρhat(-p)`, division by the nowhere-zero Gaussian multiplier, and product-rectangle test-density step. These are consistent with the prior independently reviewed derivation and its explicit product-regularity/common-domain hypotheses; no spectral projection is commuted through an unbounded field. The changed scope prose accurately limits the implication to that field-first class. The complete bounded support-derivation review therefore transfers to this exact HTML hash. This is a static proof/diff transfer only: the HTML reports an author 1440/390 check, and its print heading split is still awaiting the author's stated CSS repair; I did not run a reader or print check.

### Print-only successor transfer: e33c756c

The current B11 HTML and preserved snapshot `book/research/b11-candidate-e33c756c.html` both hash to `e33c756cc9c15afb10380765ebc112db5dad315385b91740a1e83b2891d756ab`. The exact diff `book/research/b11-e33c756c-successor.diff` from reviewed `4a15cdec…` changes only the print CSS by adding `h2{break-inside:avoid;break-after:avoid}`. No hypothesis, theorem, equation, proof, or scope text changed. The mathematical review transfers unchanged. This is a narrow static/CSS transfer; the author's 1440/390 and print rerun is not independently claimed here.
