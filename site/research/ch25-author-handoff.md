# C25 author handoff — frozen for independent review

Manuscript: `book/chapters/ch25.html`. Author draft; independent mathematical and historical reviews not yet performed. No whole Born corpus completion claim.

## Saved substance

Sections 25.1–25.15, with six full worked solutions and original-publication notes. Existing 25.1–25.9 were preserved and checked; added measurement response, one-phonon weights, count likelihood/information, harmonic limits, finite quasiharmonic pressure/expansion, Bose–Sharma–Dutta report, detector bands/scanning/temperature lag, first-order trap depletion/peak/area and ideal inverse uniqueness. Corrected literal `qquad` and differential-spacing transcription artifacts in early equations.

## Source-inspection scope

- Born/von Kármán 1912 original German article: page images 297, 302–309 inspected. Controlling alternating masses pp303–304, normal-coordinate argument pp304–305, spectral count pp305–307, three-dimensional qualification footnote p307, thermal approximation pp307–309. Receipt 20 March1912, issue15April1912. First-page acknowledgment read; not every early force-model page independently reconstructed.
- Both 1913 original German articles: all pp15–19 and65–71 page images inspected. LowT energy integral and inverse-cube averaging pp16–19; mode count, orthogonality and phase/frequency Jacobian pp66–71. Receipt29Nov1912 thermal paper;20Nov1912 distribution paper. The receipt of preceding articles must not be attributed to Born/vonKármán.
- Born1914 normal-mode development: original first/last pages185,191 inspected only; not a full reconstruction. Receipt15Jan1914 visible on last article page. Source trail only in current chapter.
- Born1915 original monograph: preface PDF10 and printed51/PDF64, printed72–73/PDF85–86 actually viewed; no claim of all122pages read. Thermal formula omits modern zero-point half term. Preface thanks Hellinger/Reiche and dates Döberitz July1915.
- Bose–Sharma–Dutta1955: accessed collected reprint, all PDF322–326/printed314–318 viewed, including plate. Not original1955journal issue. Plate itself identifies original `Trans Bose Inst20,177–180,1955`. Receipt9Feb1955, authors' report says program began1950. Apparatus3photomultipliers931A,1P28,1P22;0.25°C/s low ramp and6–10°C/s high;0.95s spectrum sweep;NaCl plate captures3,7,17s. Do not confuse H.N.Bose in cited references with S.N.Bose. Do not infer specific microscopic defects. No rights-unclear historical plate copied into chapter.
- Utah Born bibliography and selected-collected-works contents read as discovery metadata. They conflict on Born–Mayer volume75/76: left unresolved in chapter rather than silently selecting metadata. Full Born corpus remains open.

## Required independent review scope

Reconstruct all stated propositions and solutions; especially Fourier reality/mode counts, Schur-complement ordered eigenvalue asymptotics/uniformity, finite quantum tensor completeness/domain, lowT acoustic dominated convergence/constant and source convention, scattering phase/time-frequency normalization and detector units, quasiharmonic derivatives, trap peak/area and full-trace inverse. History review checks original-vs-modern separation and all precise source dates/pages/relationships. Source thumbnails are not a completed full corpus review.

## Explicit remaining corpus obligations

C25 continuation owns full lattice corpus audit/reconstruction:1914diamond model;Landé1918ionic/cohesive/compressibility sequence;Born thermochemical1919and original Haber competing trail;Bormann1919zincblende/1920sulfur and associated papers;Brody1921finite-amplitude/highT papers AND1922remarks, Born1921thermodynamicsI/BornBrody1922II;Mayer1932and Blackman1933/infrared sequence;stabilityI–IX and corrigenda,1939melting,1943thermodynamics;1943Xray,1945pyroelectricity,Bradburn1947Raman;Huang1954synthesis and coupling/long-range electrodynamics. Also screen optical activity, surface energy/Stern, Bollnow anatas/rutile and other material applications for quantum relevance. These are not excluded merely because current draft is large. Molecular coupling coordinates with C26. Born full life remains a separate portrait obligation. Bose report antecedents are citation leads, not derivations closed here.

## Frozen manuscript and check results

HTML SHA256: `8139bb48e334ea0cd8c6c012c5c154e71a13de87c7b334926829805942cfdc42`.

`code/ch25_compute.py` executed successfully after final figure repairs. Python 3.13.5; NumPy 2.2.6; SciPy 1.16.0; Matplotlib 3.9.3; float64/complex128. Inputs, quadrature intervals, grid and tolerances are in `code/ch25-results.json`. Maximum eigen residual 6.757069826888173e-16 and orthogonality error 6.955527313080394e-16. Thermal integral 25.97575760906732 versus exact 25.975757609067312. Illustrative trap peak 239.67005348657466 K; grid-integrated emission 0.9999984103990639. This is a model example, not a fit to historical data.

`code/ch25_model_checks.py` executed successfully. Finite Schur-example coefficient converges to 2.8775; the 3D vector-spring acoustic squared speed converges to 0.4 in the chosen units. Adaptive-quadrature inverse recovery relative errors at 200/230/250 K are at most 1.8874e-15; peak equation residual -2.7756e-17; two-ramp formula recovers A=5000 K. These examples supplement the written proofs, not replace them.

`code/ch25_validate.py` executed successfully using Chrome 159.0.8154.58. There are 700 mathematical expressions, 45 consecutive equation tags, 32 unique IDs and 58 resolved local links. At both 1440 and 390 px there are zero MathJax errors, zero page overflow and no failed images; page-error list is empty. Wide equations and the minimum-width plots scroll locally. All three figure captions use the shared automatic chapter prefix, without duplicated manually typed numbers.

Print validation deliberately began with one solution open and five closed. All six opened at print; the original mixed state was restored afterwards. The 28-page PDF contains all six solution headings and the final bibliography. Actual printed pages 1, 15 and 28 were visually inspected. Desktop/mobile opening and all three final desktop figure/caption screenshots were inspected; the mobile figure uses local horizontal scrolling.

The first SVG frame check found small negative text extents (approximately 1–4 px). Saved figure export was repaired with tight bounding boxes and explicit padding. All three final SVG viewBox/getBBox checks pass. Deterministic SVG salt and omitted generation dates are set in the reproduction code. Final plot units, limits, branch colors, gap, thermal normalization, illustrative trap parameters and captions were visually checked. Figures are quantitative model plots, not invented historical evidence.

The first static check also found four literal form-feed corruption artifacts where TeX `\\frac` had been damaged in the inherited draft. They were replaced with proper commands, along with a missing backslash on `\\qquad` and differential-spacing commas. Final delimiter/brace/control-character/HTML-math checks pass.

Records: `research/ch25-validation.json`, `research/ch25-source-ledger.json`, `research/ch25-claim-ledger.json`, `research/ch25-figure-manifest.json`, `research/ch25-freeze-manifest.json`, plus both executed result files. The source and figure ledgers contain file SHA256 values and explicit inspection limits. The chapter itself contains notation units, six complete solutions and the open corpus crosswalk.

Author checks are complete for this frozen selected manuscript. Independent different-model mathematical and historical reviews are pending. Whole Born crystal-corpus closure, full-life portrait acceptance, historical antecedent derivation closure and book-wide acceptance are not claimed.
