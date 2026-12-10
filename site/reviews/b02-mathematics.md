# B02 independent mathematics and scope review — Luna

## Reviewed artifact and scope

Reviewed `book/bridges/b02.html`, SHA-256 `db8f2cdd05d92671e901438cf78f6f503b0b981b46042832ef7c5be684c3c585`, byte-identical to `book/research/b02-candidate-db8f2cdd.html`. Read all displayed proofs, assumptions, three solved exercises, figure caption, source/scope boundary, `book/research/b02-proof-ledger.json`, and the exact figure data and manifest. The report covers the finite counting models and limits stated there; it does not extend them to interacting or continuum systems.

## Independent proof audit

- The labelled assignment count follows by successive choices of inverse images of the cells; the binomial factors telescope to (N!/\prod_i n_i!\). Multiplication by \(\prod_i g_i^{n_i}\) is correct for the expressly specified independent internal labels. Stars-and-bars is a bijection for arbitrary bosonic occupancies, including (n=0) and (g=1); the fermionic subset argument gives the stated count and correctly labels the exclusion rule as a physical input.
- The monotone-integral proof gives (n\log n-n+1\le\log n!\le n\log n-n+1+\log n\) for (n\ge1). With (e(0)=0), the common envelope 
  \(|e(n)|\le1+\log(n+1)\) holds. The labelled entropy error (B02.7) follows by summing (r+1) errors and is uniform at boundary occupancies. The bosonic identity \(\binom{n+g-1}{n}=\frac g{n+g}\binom{n+g}{n}\) yields the stated (3+4\log(n+g+1)\) bound; the fermionic three-factorial bound is also valid, including zero terms. Fixed-cell limits follow by continuity of (x\log x\) at zero and errors (O(\log L/L)\); the warning for a growing number of cells is necessary.
- The entropy derivatives and second derivatives are correct. On the finite feasible occupancy polytope the continuous objective attains a maximum; the strict-concavity argument extends to endpoints. For an interior maximizer, the gradient lies in the row span of independent linear constraints, producing the displayed multipliers. The bosonic domain condition \(\alpha+\beta\epsilon_i>0\) follows from \(\rho_i>0\). The tangent inequality establishes global optimality when a stationary interior point satisfies the constraints. The text appropriately leaves boundary maximizers to boundary analysis and does not assert \(\beta>0\) universally.
- Expanding the (N)-fold one-particle partition function gives the exact multinomial canonical law. The relative-entropy inequality is valid even when trial coordinates vanish; equality occurs only at (p=q). The compact-set minimum (c_\delta>0), together with at most ((N+1)^r) occupancy vectors, proves the stated fixed-(r) concentration bound without using a Gaussian limit.

## Solved problems and figure

All three solution proofs check out. Problem 1's bosonic remainder has derivative \(\log(1+a)\) and integrates to \(0\le b(a)\le a^2/2\); the fermionic remainder has derivative \(\log(1-a)\), giving the stated uniform (a\le a_0<1\) lower bound. Problem 2's fixed-(g\) product formula grows at most polynomially, so \(\log W_B/n\to0\), without implying a single microstate. Problem 3 uses independent Bernoulli indicators to derive exactly \(\operatorname{Var}(n/N)=q(1-q)/N\), and correctly stops short of a central-limit claim.

Independently executed `book/reviews/b02-luna-check.py`. It checks the factorial bounds for (n=1\ldots10{,}000), the B02.5 envelope for (n=0\ldots10{,}000), the boson and fermion finite-error bounds on (0\le n\le100,1\le g\le100), all 263 plotted CSV rows against exact integer `math.comb` multiplicities and the displayed binary-entropy bound, the dilute inequalities at four (a_0) values through (0.999), and both manifest hashes. All checks pass. This finite sweep supplements but does not replace the analytic proofs.

The SVG is correctly described as exact binomial counts with logarithms used for plotting coordinates; its figure caption explicitly says the plotted grid illustrates rather than proves the uniform theorem. CSV multiplicities are exact integer strings. The manifest matches the actual SVG (`d23f3bd0…`) and CSV (`40d2fa56…`) hashes. All local `href`/`src` targets in B02 resolve.

## Verdict and boundaries

Bounded mathematical/scope PASS for this exact HTML hash. No proof defect found in the selected claims or exercises. The chapter correctly keeps spin–statistics, Bose condensation, interacting thermodynamic limits, continuum density of states, ensemble equivalence, central-limit results, and the classical continuum Gibbs correction outside this result. Its source paragraph presents the chapter links as reading paths and makes no claim that the modern derivations are transcribed from the cited originals.

The attached `book/research/b02-reader-results.json` is bound to this exact HTML hash and reports 1440/390 widths, 206 MathJax nodes, zero reported errors/broken images/missing anchors, mixed details-state restoration, and an eight-page A4 output with all three solutions present. I inspected that result file but did not independently rerun its browser/print workflow; this report is not an independent visual-render verdict. Terra's separate review remains distinct.

## Status-only successor transfer

For the B02 successor `book/bridges/b02.html`, the exact predecessor remains `book/research/b02-candidate-db8f2cdd.html` at `db8f2cdd05d92671e901438cf78f6f503b0b981b46042832ef7c5be684c3c585`; the current live bytes hash to `1ff48c6e432065295d53de2fe68b90b75329f1041922f15e404070a16a93b6f8`. I checked `book/research/b02-status-successor.diff`: it changes only the eyebrow and final review/status paragraph, adding links to the separate Terra and Luna reviews. No proof, equation, solution, source-attribution, figure, or code content changed. The final paragraph accurately describes my bounded scope while keeping the chapter's exclusions. Thus the bounded B02 mathematics verdict above transfers to the exact successor hash.

The SVG and CSV retain their reviewed hashes (`d23f3bd0…`, `40d2fa56…`), and the independent checker remains unchanged. The current reader-results file is now bound to the successor HTML hash. The proof ledger still records the predecessor hash and its pending-review status at the time of this check; its metadata should be synchronized separately before treating the ledger as current.
