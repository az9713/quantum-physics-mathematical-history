# C27 frozen author handoff

Actual chapter: `book/chapters/ch27.html`.

SHA-256: `8fc3a44a11e5d448dd10157152511d0f774da428815474983b5d0474676897b7`.

Complete main author manuscript:24 sections,42 consecutively numbered equations,8 complete worked solutions,4 quantitative scientific SVGs,862 actually rendered MathJax expressions; approximately12,200 whitespace-delimited words including mathematical/source text. No independent acceptance has been performed by this author.

## Mathematical scope actually written

Local phase-space count and kinetic coefficient; explicit Coulomb domain/finite potential; signed Coulomb positivity; quantitative L5/3 uniform-convexity lemma; direct whole-space existence via strongly Cauchy minimizing sequences, with Fatou lower semicontinuity and attraction continuity; uniqueness; Euler/complementarity; potential continuity/radial Newton formula; charge=min(N,Z), positive-ion compact support, neutral infinite support and N>Z equality-constraint nonattainment. Scaling, origin cusp, universal screening equation, rigorous neutral144-tail limit, virial/slope energy identities. Separate directed interval coarse shooting method, bounded-continuous-potential cube spectral theorem with explicit finite lattice/partition error, spin-resolved homogeneous exchange calculation, orbital gradient bound, Fermi–Amaldi self-field/size-consistency limits. Original angular envelope and Rydberg zero-energy orbital/phase/Riccati calculation, with rigorous zero-energy coefficient convergence. Early1923 entropy/1924 artificial-cell inconsistency reconstructed. General interacting Lieb–Simon/Scott proofs are explicitly not claimed.

## Actual executed author evidence

- `code/ch27-certified-shoot.py`: directed mpmath.iv30digits, initialradius1e-6, whole-step Taylor intervalboxes, positive-domain event checks. Actual certificates `research/ch27-shoot-certificates.json`, stdout `ch27-shoot-run.txt`. Endpoint1.58 turns upward atx3.1837 with derivative lowerbound5.0568e-6;1.60 satisfies forced-zero discriminant lowerbound1.8250e-6 atx1.9497. Thus1.58<s<1.60. Finer numerical digits are not promoted to this certificate.
- `code/ch27-compute.py`: BVP in q=sqrt(xi), Robin outercondition atR100/1000/10000. Slopes1.5880710226468/1.5880710226317/1.5880710226300; energycoefficient estimate.76874512422; certifiedcoarse energycoefficient bracket(.76483814575,.77451964127). Ordinary numerical estimates, not rigorous endpoint certificates beyond stated bracket. Saved actual outputs `code/ch27-results.json` and `research/ch27-compute-run.txt`.
- Direct angular-integral quadrature between turning radii, exact lattice enumeration for finite cube, originalThomas548 Csfirst10rows comparison, and selectedelectron zeroenergyintegration. Csfirst/seventhzeros2r=.0711749/23.411703 vsoriginal.070/23.4; asymptoticphaseestimate4.168868 atR1000 vsoriginalinterpolation4.16. SourceoriginalPhi0prints3.2; modernfiniteRintegral3.922556, separatelyqualified numerical discrepancy without inventedcause/erratum.
- `code/ch27-check.py`: actual desktop1440/mobile390; document widths1440/390, no MathJax errors, failedimages, pageerrors, duplicateIDs, brokenlocal links or raw-angle/brace static defects.42 contiguoustags.864 staticdelimitersegments include2MathJaxconfigurationpairs;862 actualrenderedcontainers. All8solutions expandforprint and restore mixed prioropen states.39-pageprintPDF, first/solutionpageimages actuallyviewed. Actual finalhash in `ch27-check-results.json`.
- Four SVGs/PNGcompanions actually viewed, including updated angularplot after turningpoint quadrature repair. Browser figure and proof snapshots actually viewed at desktop/mobile. Wide scientific figures have local horizontal scrolling onmobile, retaining readable labels without document overflow; print resets figures tofitpage. No sharedstylesheet edits.

## Source inspection and limitations

Exact edition/source/image distinctions in `ch27-source-ledger.md`. Thomas all542–548 pluspublishercover; Fermi Italian1927 original-language1962reprint278–282 pluseditorintro277; Italianangular283–286; ItalianRydberg287–290; actualoriginalGermanZPhys48:73–79 and49:550–554; originalvolume48contentsclosure5April1928; Nature121502letter actualpage31March1928;1923entropyreprint114–117;1924identical-elementsreprint124–129; Fermi–Amaldi collected592–596; Dirac1930actual376,382–385; Lieb–Simon actual26–27,29–30,57. Original-language collectedreprints are not mislabeled originaljournalfacsimiles. Latereditorialaccounts and correctionnote are explicitly distinguished. No rights toembedhistoricalfacsimiles asserted; chapter embeds computedfigures only.

Fermi–Amaldi laterrelativisticorbitaltables, Leipzigadditionalapplicationpapers and1923internal-partition/ionizationpapers remain precise unclosed bookobligations in `ch27-remaining-obligations.md`; mainchapter has no complete-career/corpus claim. Fullnegative-energyquantum-defect asymptotictheorem is not silently inferred fromprovedzeroenergyphase. No newexperimentreduction/uncertaintyclaim orspinstatisticstheorem.

## Independent review route

Root must route the actual frozenfile and evidence to separate different-model mathematics and historical reviewers. Essential scrutiny: quantitative uniformconvexity/directmethod; multiplier/charge-saturation endpoints; rigorousneutral-tail argument; intervaleventcertificate; finiteboxminmax/bracketing; originalDiracspincoefficientdistinction; originalPhi0table discrepancy; zeroenergyphaseproof vslarge-nspectralinterpretation. Sourcehistoryacceptance is separate from mathematics. Author stream remains available for located repairs and substantive saved-hash rechecks.

Only C27-owned HTML/research/code/figures/source assets were written, plus the specifically authorized C22 finalreviewaddendum. No sharedauthor/plan/index/productionstate edits, publication, deployment or commit.


REPAIR FREEZE: 83903f4c0ff0b53ad916981774b20f137e95b14d425b258d56760f17008228bb
24 sections,42 equations,8 complete solutions; author checks 1440/390 MathJax clean, no broken resources or document overflow,42 print pages,1001 rendered math nodes. Actual final four figure PNGs and mobile phase/print solution views inspected. Scaled solver/direct quadrature executed. Independent substantive math/history recheck requested; no acceptance claimed.


FINAL PHASE REPAIR FREEZE 1148f1ffb7bd9ce092f544cad6fc473b6fd3b68f996ece13187d5ff26969d95f: analytic quadrature reference constructed from limiting coefficient vectors; W retained without unproved amplitude. Standard J/Y normalization explicitly computational input only. Continuous coefficient angle derivative fixes unwrapping; zero count is check. Final author validation refreshed, substantive reviewer recheck pending.
