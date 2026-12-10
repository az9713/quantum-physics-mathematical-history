# C65-S02 independent current-version mathematics and reader review

**Reviewer:** Luna, independent model review  
**Current artifact:** `book/chapters/ch65-s02.html`  
**Raw HTML SHA-256:** `b560ad9e8c7c7edfd64b2bf6662e25c591e2d2e56149c4f4a5042db93e9deb9f`  
**Navigation-stripped science SHA-256:** `d47754da98a1f31d55a7d7699c949314ee50b0511553d258327a5168d68bbc5e`  
**Disposition:** Bounded PASS for the displayed equal-mass SU(2), one-loop on-shell calculation, its figure/solutions, and the verified current rendering. This is not a page-level reconstruction of the original Gasser–Leutwyler article or a general chiral-perturbation-theory result.

## Independent mathematics checks

I read the current chapter’s §§1–8, displayed equations S02.1–S02.24 (including the unnumbered intermediate displays S02.9a and S02.20a), all five solutions, the bubble SVG/caption, and the source/scope statements. I independently reconstructed the main normalization-sensitive algebra and compared it with the displayed derivation. My check script is `book/reviews/ch65-s02-s02-luna-check.py`; its hash-bound result is `book/reviews/ch65-s02-s02-luna-check-results.json`.

- For the rank-two bubble numerator, writing (I_{mu\nu}=a\eta_{mu\nu}+bP_\mu P_\nu), the trace and double contraction give (da+sb=A+mB) and (sa+s^2b=sA/2+s^2B/4). Solving reproduces S02.11. Substitution into the crossed 1212 numerator independently gives the displayed (C_A,C_B). Expanding at (d=4-2\epsilon) reproduces both (O(\epsilon)) coefficients; multiplying those terms by the pole in the scalar integral and summing the (t,u) channels gives S02.16.
- The scalar bubble parameter integral has the stated subtraction at zero, (16\pi^2\bar J(4m)=2), and above-threshold imaginary part (\operatorname{Im}\bar J=\sigma/(16\pi)). I checked the below-threshold closed form against direct numerical integration at four points. The threshold value and branch behavior agree with the plotted curve and caption.
- The explicit two-quantum-field contractions of the derivative and mass six-pion vertices yield the coefficients shown in S02.17. Combined with external residues and the three bubble channels, the pole is the stated quadratic polynomial. The stated (l_1,l_2) subtractions cancel its three structures; the (l_3,l_4) terms cancel the mass and axial-current poles. The beta functions and scale derivative of the final loop polynomial cancel with the local terms.
- I substituted the full displayed amplitude into both threshold projections. In (A(0,4x,0)), (C_t=x^2) and (\bar J(4x)\ne0); retaining this crossed bubble reproduces the (49-63L/2) and (4-3L) constants in S02.23. Dropping it would fail both threshold expressions. The local-basis determinant is (-4), which establishes only the stated on-shell polynomial independence.
- Replacing the leading parameters with (M_\pi,F_\pi) gives the sign and finite terms in S02.20a–S02.22. In the fixed-nonzero-invariant chiral limit, the logarithms cancel and the remaining polynomial is (5s^2/9+13(t^2+u^2)/18). The scope remains the declared parametrization, degenerate masses, no electromagnetism, specified axial-source element, and one-loop (2\to2) scattering.

I checked each of the five worked solutions against its displayed equations: the threshold bubble integral, tensor equations, crossed-threshold term, scale cancellation, and chiral limit. Their factors and order-of-limits statement agree with the main text.

## Figure and reader/print validation

The plotted SVG is `book/research/ch65-s02-bubble.svg`, SHA-256 `687108b9475e952e060f9731ec022efef47abee871769aba17537e9ae92c9ea8`. It is a deterministic evaluation of the subtracted bubble, with local couplings excluded as stated.

My independent browser/print capture is `book/reviews/ch65-s02-s02-luna-reader.json`, produced by `book/reviews/ch65-s02-s02-luna-reader.py`. At 1440 px and 390 px, all 233 MathJax containers rendered, with no MathJax errors, page errors, broken images, broken anchors, or document-width overflow. At mobile width the plot scrolls within its container (354 px viewport, 720 px content); the document remains 390 px wide. A mixed open/closed pattern of all five solution disclosures was restored exactly after printing.

The independently generated PDF has nine pages, contains every solution label and body passage, and has no extracted text outside the page bounds. My PDF SHA-256 is `02715a54497981f95a7057e8a590b276f305b80138ee557e0166e90ba588921d`. I visually inspected the 1440 px and 390 px captures and actual print pages 3, 6, 8, and 9. Equations S02.9–S02.10, the physical amplitude, threshold expressions, all worked solutions, and scope/source text are legible in those samples; I found no clipped tags, equation collisions, or cut-off solution content. Print navigation is absent.

## Exact status-successor and source limits

I verified the preserved predecessor `abf179c0819497cf4fe88bebb9a709c147c55739599d5c19ef4c54ffb945d24c` and `book/research/ch65-s02-status-successor.diff`. The only science-text changes are removal of the draft eyebrow and replacement of the stale pending-review sentence with a link to the earlier reader/math review. The navigation-stripped current bytes equal the successor’s recorded science hash above; no equation, proof, figure, source claim, or limitation changed. Thus this independent current-version review binds to the current raw and science hashes listed above.

The chapter correctly states that the original Gasser–Leutwyler journal page images and exact source-convention mapping were not inspected; it uses an accessible searchable transcription and identifies its own declared convention. The later Knecht–Nehme preprint p.6 Eq. (17) was visually checked for threshold comparison, not used as a substitute proof or priority claim. General scalar/pseudoscalar sources, two loops, and full original-source coverage remain outside this bounded verdict.
