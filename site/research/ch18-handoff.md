# C18 full author manuscript handoff

Repaired frozen HTML: `book/chapters/ch18.html`, SHA256 `ca8906a775d787583c4d17a9436d358108a65bba8b0a75465747702bda5bd699`, 86,140 bytes. Forty numbered equations, five complete additional problem solutions, two quantitative figures. The initial author freeze `a5ca178c6d0de2ce729b3fa257f5fb92050981f9da672ad20aef4f8b1d375a53` was revised after independent mathematical review.

## Controlling repair and review status

Read the full initial independent report and all follow-up findings. Every mathematical finding and precision follow-up was repaired; exact mapping is in `research/ch18-repair-log.md`. The reviewer actually rechecked the saved final hash and recorded **bounded mathematical pass after substantive recheck** in `book/reviews/ch18-mathematics.md`, limited to C18-R01–R12, all five solutions and both scientific figures. Its final recheck separately exercised finite-system mixtures and commutator/noise identities, re-ran independent numerical/figure checks and checked1440/390rendering. This mathematical pass does not constitute historical acceptance or close original-source gaps. No author self-acceptance is asserted.

The final measurement proof includes concrete L2 tensor identification, strongly commuting spectral projections and a full Borel joint PVM, finite-tensor arbitrary-particle-projection identities extended by norm continuity, and almost-everywhere conditional rays. Unbounded differences are only symmetric on a stated invariant common domain; their required bounds are derived directly by vector Cauchy–Schwarz. Problem18.1 now constructs the full self-adjoint shear by unitary domain transport. Historical sign, width-subscript, phase-power, deboost, record-phase and literal-print qualifications are explicit.

## Mathematics review target

Read the whole chapter, including every solution. High-risk proof locations:

1. `#covariance-theorem`: D(A) intersect D(B) form covariance, residual proof, zero-variance branch, exact equality. `#commutator-theorem`: D(AB) intersect D(BA) for operator expectations. `#mixtures`: countable direct-sum proof with finite summed second moments and common equality scalar.
2. `#domains`: periodic interval boundary identity and constant counterexample. `#line-uncertainty`: full H1 plus xpsi L2 cutoff endpoint/tail proof, without a presumed pointwise endpoint limit.
3. `#equality`: all chirped Gaussians via weak ODE, normalization, real/complex Gaussian integrals, Fourier branch, covariance vs product equality, mixed equality implies purity. `#evolution`: Schwartz Fourier product rule, free covariance evolution and contracting packet.
4. `#measurement`: exact norm-preserving shear, partial Fourier generator, output signs, calibration, noise/backaction, convolution/conditional normalization, conditional Gaussian width and probe correlations. `#counterexample`: swap, zero noise and finite disturbance. `#error-disturbance`: bounded theorem plus explicitly qualified invariant-domain extension, full commutator/triangle proof.
5. `#microscope`: flat-pupil scalar Fourier model, finite first-zero resolution and infinite variance; wavelength/angle approximations identified. `#kennard-weyl`: Kennard residual argument with endpoint control. `#robertson`: angular example conditional on stated finite representation, no representation construction claimed. `#coherence`: finite record model, Gaussian overlap. `#time-energy`: finite-matrix derivative/local dynamical time.
6. Five fully solved exercises: covariance shear, non-Gaussian moments, pointer bias, restricted vs unrestricted future-width optimum, two-level time scale with excluded0/0instants.

## Historical/source review target

`research/ch18-source-ledger.md` records actual read limits; controlling final updates supersede earlier pending acquisition notes. Masters/page images have actual hashes in `research/ch18-source-manifest.json`.

- Heisenberg published27-page original contains correction197–198. Separate26-page offprint-style copy omits it and is explicitly distinguished. Controlling microscope/Gaussian/free-evolution/receipt/correction images inspected.
- Kennard original326–352 extracted from IA original volume.326 confirms17July1927receipt despite publisher April1927issue metadata.338 quadratic phase,339 residual proof,340 alternative/single-observation distinction,352 acknowledgements inspected.
- Robertson original163–164 both inspected: author18June1929 vs issue1July. Condon573–574 both inspected: author10May vs issue31May. Reciprocal acknowledgements document discussions without invented contents. Condon printed normalization discrepancies literally recorded without guessing causes.
- Bohr originalNature580/582–583 inspected: Como relatedlecture date and aperture factors. No verbatim1927lecture claim.
- Ozawa author-preprintPDF2–3eq7–15 inspected, separated from publisher metadata. Modern rms framework is not attributed to1927; swap is our reconstruction, not his optical model.
- ORIGINAL ACCESS GAPS: Weyl1928firstedition66/272 and Schrödinger1930German296–303. Bibliographic records and annotated English translation clearly labeled. TranslationPDF4/7/8 actually viewed; squared covariance discrepancy attributed only to that translation. No invented DOI or original dates.

## Actual author checks

Executed `code/ch18_compute.py`; outputs `code/ch18-results.json` and run log. Python3.13.5,NumPy2.2.6,SciPy1.16.0,Matplotlib3.9.3,float64 quadrature epsabs/epsrel2e-11. Gaussian normalization/moments, complex Fourier quadrature at5momenta per chirp, determinant identities, pointer covariance, swap inequality, focus, aperture truncated integral checked. Largest recorded Fourier residual1.66e-14. These checks support rather than replace proofs.

Generated PNGs actually inspected for both figures. Correct normalization/axes, common position densities, momentum broadening, negative-chirp contraction, sinc sidelobes and linear second-moment divergence. Code/hash manifest retained; deterministic SVG hash salt and Date metadata fixed.

Executed final `code/ch18-check.py`: Chrome159.0.8154.58;1440/390widths;666MathJax containers each;zero math/page errors;all images loaded;no document overflow;64local links;40sequential equations;no duplicate anchors;both SVGbounds within viewBox. All5solutions opened during actualPDFprint, mixed original open-state restored. Screenshots/printPDF retained. Final mobile figure layout uses plot-only horizontal scrolling with captions fixed to viewport.

Additional `code/ch18-repair-check.py` executed successfully. Complex conditional momentum moments at three outcomes agree within1.6e-13; non-position rank-one joint probability agrees between physical-q and calibrated-m quadratures within1.2e-16; a non-Schwartz rational-tail shear example has finite required moments, with numerical derivative residual below7e-11; Kennard phase/width relation agrees within5e-16. Actual output `research/ch18-repair-checks.json` retains parameters and tolerances. These are author checks distinct from the reviewer's independent computations.

## Remaining work

The bounded mathematics recheck is now recorded. Separate historical review and the two original access gaps remain outstanding; author launched no subagents and did not self-accept. `research/ch18-remaining-obligations.md` explicitly tracks broader radiation, rotor/rack, diffraction, Kennardfield/oscillator and Bohrpublication-version work proposed for later book coverage. Those are not claimed closed by the canonical theorem. Root integrates assignments into the shared register. No shared stylesheet/index/state/otherchapter modified.
