# C16 author checkpoint

Author agent /root/author_ch16; parent /root. Exclusive ownership chapter16 and ch16-prefixed research/code/figures. Do not modify shared files. Parent arranges different-model reviews after freeze. No independent acceptance.

## Manuscript

book/chapters/ch16.html: sections16.1–16.8 authored directly in HTML. No closing tags yet; continue appending. Sections16.1–16.5 have KNOWN DELIMITER DEFECT: some inline LaTex delimiters consumed by JS escapes, leaving ordinary (math) with interior LaTex intact. Repair explicitly before checks. Sections16.6 onward used String.raw and have intact delimiters.

Written proofs: free3D Fourier/self-adjoint H; outgoing/incoming Green sign; compact-source resolvent limit; stationary integral equivalence; compact bounded potential α<1 theorem with uniform Born/error bounds; stationary ensemble flux with angular interference subtraction; ball amplitude; optical theorem and second order.

Next: radial barrier/swave/lowenergy; finite atomic channels; Coulomb failure and fixed-swave sharp-screened log phase theorem; Born portrait; worked exercises; scope/notation/sources. Then executed checkers and SVG figures; actual image inspection;1440/390/print; ledgers; freeze hash/review handoff.

## Sources

book/research/ch16-sources/born1926a.pdf is ORIGINAL German5pages from fisicafundamental.net/relicario/doc/Born-1926.pdf. SHA256 81ace4732c03810c221e1dddc813338e11c60aecf82ba847ef004bffe76e2bab. Receipt25June1926; p865 correction amplitude→square; p866 philosophical qualification. Extracted txt; rendered a-page1,3,4png not yet visually inspected.

born1926b.pdf is NOT ORIGINAL despite filename: D.H.Delphenich25-page English translation from informationphilosopher.com/solutions/scientists/born/QMCollisions2_1926.pdf. SHA256714d9efbb7eaddbcda54b850ff273c7b17d6823d867853c76ade9d384f529113. Rename/label clearly. Header1927 erroneous versus original metadata1926. Translation §§1–3,6–9 actually read. §6 assumes3D convergence rather than proves; author theorem deliberately narrower. Wiener acknowledgement intro footnote. Princeton original URL gives401; Springer PDF redirects metadata. No full German final paper inspected.

Translation §§8–9 thresholds/Ramsauer/Lenard/diffraction. Dymond letter to Franck only Born's reported source; not inspected letter. No quantitative experimental confirmation established.

lippmann1950.pdf original12page scan fisicafundamental.net/relicario/doc/Lippmann-Schwinger.pdf, no textlayer; visual inspection still needed.

Trails Born1926a ZPhys37:863–867 DOI10.1007/BF01397477;1926b ZPhys38:803–827 DOI10.1007/BF01397184. Receipt latter21July1926 translation. Springer issue metadataDec/Nov conflicts secondary actual issue dates; keep distinct/unresolved. Further Born1926 Göttinger Zur Wellenmechanik der Stoßvorgänge pp146–160 and1927 Quantenmechanik und Statistik remain corpus obligations.

## Technical continuation

U=2μV/ℏ²; ballg=U0a², α=|g|/2,M=|g|a/3. Radial barrier L=κcotκa; S0=e^-2ika(L+ik)/(L-ik); f0=(S0-1)/(2ik). a_s=a−a tanh√g/√g for positiveg; attractive tan version. Prove angular average connection without assuming angular momentum framework.

Coulomb plan: U=2kη/r,ρ=kr,w±=exp±i(ρ−ηln2ρ); residual(-η²±iη)/ρ². First-order variation matrix with integrable Oρ^-2 perturbation gives exact basis via Volterra contraction. Regular realu~Csin(ρ−ηln2ρ+σ0). Sharp cutoffR: S0R=e^-2ikR(u'+iku)/(u'−iku)~exp2i(σ0−ηln2kR); rephase exp2iηln2kR. Fixedswave theorem only, not full angular distribution. Formal Yukawa V=C exp(-r/R)/r gives fB=-2μC/[ℏ²(q²+R^-2)], α=2μ|C|R/ℏ² diverges. Nonforward Born squared agrees algebraically with classical Rutherford asR∞ but bound is nonuniform. Full exact quantum Coulomb formula not yet planned/proved; keep scope honest.

## Resume update
Sections 16.9 and 16.10 now saved: exact radial step, uniform small-coupling low-energy bound, scattering length/resonance limits, finite-channel contraction/amplitudes/velocity flux, multichannel optical theorem and real-symmetric reciprocity, controlled threshold continuity. Next append Coulomb Volterra proof, portrait, solutions, scope/sources; fix known early delimiters; then figures and actual source/browser checks. C17 requests only stable finite-channels anchor (now exists).

## Expanded source-grounded continuation
Sections16.11–16.13 saved. Fixed-swave Coulomb Volterra construction, full1D ordered Born iteration/conservation, and original Göttingen hydrogen1s→2s/Cartesian2p form factors and total integrated cross sections/limits. Acquired all15GDZ originalpages146–160 and visually inspected every page. Page146 says presented14Jan1927 despite1926volume. Source equations43/44p159 appear inconsistent with direct integration ofeq32p156: threshold coefficient recomputed2048/729 instead ofprinted14.9; requires numerical and independent review. Earlydelimiterrepair executed, but only final browser can settle remainingTeX. Do not rerun repair-delimiters script: manual replacements require care. SourcesLSoriginalp469,473–475 inspected; Born1954lecturePDFacquiredp1–2inspected. Next portrait/problems/scope/sources, computationalfigures/quadrature checks, static/browser checks, ledgers and frozenhash.

## FINAL AUTHOR FREEZE
Manuscript complete author draft; SHA2560cae2b60410942129495497996abc278fc76d75aa2c6b5418be68b0e37f83677. Fullhandoff book/research/ch16-review-handoff.md. Actual finalbrowser955MathJax,zeroerrors,1440/390nooverflow,allimages,7printsolutionsandrestorationpass. Sourcegapclosed: IAoriginalBorn1926b25ppallviewed plusWentzel4ppallviewed; sourceledgerupdated. SourcecomparisonSUPERSEDESearliercheckpoint claimaboutlogcoefficientfactor2: p158eq41PLUSrequiresMINUS,explains14.9threshold; p159eq44logargis d_star/(3K),leadinglogcoeffclose,materialconstant+4.26vs−4.62440797756. Historicalrayconjugationprefactorfixed;problemA>0fixed. Independentmathreviewer /root/review_ch19_math nowrecheckingfinalhash;historyreviewstillrequired.Parentownsacceptance.No furthermanuscriptmutationbeforefindings.
