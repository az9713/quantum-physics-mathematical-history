# C24-S01 independent mathematics and source-bounds review

Reviewed artifact: `book/chapters/ch24-s01.html`

Exact SHA-256: `3769c1e4d27bf11cf3e79de1aaf54494dd80675b6770a63b34a64ba949a743d4`

## Verdict and scope

Bounded mathematics and source-bounds review: **PASS** for the claims and calculations present in these exact HTML bytes. This does not certify the entire historical corpus, inaccessible original issue records, or reader/print behavior; the author checkpoint records those separate checks. The report is limited to C24-S01 and is not a verdict on parent C24.

I independently read the chapter and its source audit, compared the relevant Bose reprint pages against the chapter's literal attributions, and ran `book/reviews/ch24-s01-luna-independent.py`. Its machine-readable result is `book/reviews/ch24-s01-luna-independent.json`, which names the exact target HTML SHA. Symbolic checks supplement, and do not replace, the displayed derivations.

## Mathematics

### Elastic recoil

With initial neutron velocity `v>0`, stationary target, and one-dimensional elastic scattering, the two conservation equations are

`m v = m v_n' + M V'`,

`m v^2 = m (v_n')^2 + M (V')^2`.

After excluding the unchanged-velocity solution, solving gives `v_n'=(m−M)v/(m+M)` and `V'=2mv/(m+M)`. Thus target momentum is `P=2mMv/(m+M)` and `dP/dM=2m^2v/(m+M)^2>0`: for this fixed-speed model, momentum transfer is monotone in target mass and tends to `2mv`; it does not peak at `M=m`. The target energy fraction is `4mM/(m+M)^2`, whose derivative is `4m(m−M)/(m+M)^3`; it has its unique maximum, equal to one, at `M=m`. The manuscript correctly distinguishes these two observables and does not claim the ideal head-on event models angular averaging or detector response.

The cited 1937 reprint page literally makes a momentum-transfer statement about approximately equal masses. The chapter reports that wording and compares it to the explicitly stated modern collision model without assigning an editorial or physical cause to the discrepancy.

### Rectangular barrier

For the stated constant barrier with `0<E<V0`, the interior equation is `ψ''=κ²ψ`. Propagation of the state `(ψ,ψ'/k)` across width `d` is by

`T=[[cosh(κd),(k/κ)sinh(κd)],[(κ/k)sinh(κd),cosh(κd)]]`.

The exterior boundary data are `(1+r,i(1−r))` on the left and `t e^(ikd)(1,i)` on the right. Solving these two linear equations gives

`|t|^−2 = cosh²(κd)+[(κ²−k²)/(2kκ)]² sinh²(κd)`.

Using `cosh²=1+sinh²` and `k²+κ²=2mV0/ℏ²` reduces this to the chapter's Eq. (24S.5). Equal exterior wave numbers make the transmitted-current ratio `T=|t|²`; it is strictly positive for finite `d`. The thick-barrier asymptotic is proportional to `e^(−2κd)`. The manuscript correctly labels this a one-dimensional model and does not turn it into a nuclear cross-section calculation.

### Poynting balance

The SI Maxwell equations and identity `∇·(E×B)=B·(∇×E)−E·(∇×B)` give, with the manuscript's definitions of `u` and `S`,

`∂_t u + ∇·S = −J·E`.

The signs of both curl terms and of the work term are correct. The inference about zero average net work is stated only after imposing the periodic stored-field condition and zero net flux through the chosen boundary; that is an energy-balance implication, not a construction of a stable nonradiating atom.

### Preparation uncertainty and Gaussian equality

For a normalized state in the common domains specified in the manuscript, let `Q=q−⟨q⟩` and `P=p−⟨p⟩`. Cauchy–Schwarz gives `σq σp≥|⟨Qψ,Pψ⟩|`; taking the imaginary part and using `[q,p]=iℏ` yields `σq σp≥ℏ/2`. For `ψ(q)=(2πs²)^−1/4 exp(−q²/(4s²))`, direct integration gives `⟨q⟩=⟨p⟩=0`, `⟨q²⟩=s²`, and from `pψ=iℏqψ/(2s²)`, `⟨p²⟩=ℏ²/(4s²)`. The product is exactly `ℏ/2`. The text accurately separates this preparation spread from apparatus-specific error–disturbance claims and does not infer Bose's intended definition from the printed strict sign.

## Source and attribution boundaries

The source audit identifies the 1929, 1936/37, and 1944 Bose texts as collected reprints and records inspection of the cited leaves. The chapter's summary of the 1929 Poynting-vector proposal remains attributed to Bose and explicitly treats the SI field calculation as modern. Its 1937 nuclear discussion attributes experimental and theoretical contributions to named researchers instead of assigning discovery to Bose. Its account of the 1944 address reports an argument and question without claiming an endorsed interpretation or a later hidden-variable theory.

On the exact reviewed HTML, the July 1944 Piaggio original page is identified as inspected; the October West/Piaggio items are expressly limited to publisher abstracts. That is an accurate limitation for these bytes. The source audit now records later recovered October issue pages and the separate Current Science summary, but those are not silently attributed to this HTML hash; a narrow source-status successor may update the chapter after this review hold is released. The chapter also accurately says its Bose materials are reprints rather than inspected original issue scans, and presents its collision, barrier, and modern uncertainty derivations as explanatory calculations rather than Bose's own derivations.

## Reproducible check

`python book/reviews/ch24-s01-luna-independent.py` completed successfully. The JSON result records the target hash and verifies the collision derivatives, barrier matching/transmission identity, Poynting sign coefficients, and Gaussian uncertainty product. It is computational corroboration of the written argument, not a substitute for it.

## Narrow source-only successor transfer

The author subsequently froze C24-S01 as `e3e95a0dd86c6be14176997ceb75d01a85d14cd9e3f1b467ed8e42186f65fc12`. I reviewed `book/research/ch24-bose-addresses-source-successor.diff` against the exact predecessor HTML named in the diff and confirmed the changes are limited to source-history wording and references: the October West/Piaggio claim now says their original October pages 464–465 were inspected; the source heading is renamed “Sources and limits”; and it adds the inspected January 1944 Current Science summary with an explicit M.A.G.-signed, non-verbatim limitation and the corresponding literal equation features. No mathematical prose, equation, or solution changed. Accordingly, the mathematical PASS above transfers to this successor as an exact source-only delta. This is not an independent review of the newly added historical claims or reader output.
