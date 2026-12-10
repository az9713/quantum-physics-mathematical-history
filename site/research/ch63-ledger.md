# Chapter 63 author evidence and remaining ledger

Manuscript SHA-256 2ECFBCBC21F12C0045ABADDDAE6C7EE27BE4D62CE39ADB776CEFB418185F3F11. Status: author draft, source-bounded and loop-input-conditional; independent mathematical and historical reviews not yet done. C62 author is separately deriving the one-loop diagrams; that manuscript is not yet accepted and is not cited as an established proof here.

## Sources and claims
- Politzer PRL 30 1346–1349 (1973), DOI 10.1103/PhysRevLett.30.1346: actual printed pp1346–1349 inspected from Caltech institutional PDF. p1347 equations 2–8 yield RG structure, Landau-gauge coefficients, normalization and flow; p1348 discusses weak-coupling limitation, proposed dynamical breaking, NJL and acknowledges Coleman and Erick Weinberg; p1349 note 10 cites Gross and Wilczek. The source reports but does not lay out individual loop integrals; chapter explicitly takes them as conditional inputs.
- Gross/Wilczek PRL 30 1343–1346 (1973), DOI 10.1103/PhysRevLett.30.1343: publisher record, web text for reception and reciprocal reference checked; complete original page images not inspected in this chapter. Direct publisher PDF request returned an automated browser challenge, no bypass attempted. C62 independently owns full original treatment.
- Politzer 2004 Nobel lecture is retrospective and used as such for personal account of Erick Weinberg, not to prove 1973 private conversations. Full biographical corpus remains unreviewed.

## Equations, status, conventions
63.1–3 reconstruct original RG algebra conditional on reported Landau-gauge graph coefficients and anomalous-dimension convention. 63.4 maps c1=CA/2, c2=n_f TF/2 to SU(Nc) fundamental result using group-completeness argument. 63.5–6 solve the one-loop truncated ODE exactly, on positive branch μ>Λ with b0>0. 63.7 scheme transformation assumes α'=α+cα²+O(α³); 63.8 leading matching assumes equality at μ=m and perturbative effective theories. 63.9 is a generic conditional observable, not an empirical measurement, not a computed process coefficient or error bound. ℏ=c=1, μ and Λ energy, α=g²/(4π), Y notation not used. No nonperturbative existence/confinement/mass-gap result is claimed.

## Figure and verification
ch63-running.py generates SVG/PNG; fixed Nc=3 and nf=3,5,8; domain Q/Λ=10 to 100000, dimensionless. Output endpoints recorded in ch63-running-output.txt; curves and axes visually inspected; no experimental data claimed. Python/NumPy/Matplotlib double precision; no random input. ch63-check.py executed: viewport/document widths 1440/1440 and 390/390, zero MathJax merrors, page errors, missing images or internal anchors. Local links check reports 14 and zero missing. Actual A4 PDF 7 pages; opening and figure page inspected; extracted text confirms four worked solutions and sources. Source images and actual 1440/390 full captures inspected; mobile figure min-width was repaired then checks rerun. Separate independent review remains required. Full loop-integral computation, specific high-energy experimental data/uncertainty analysis and broad lifetime corpus remain explicitly open.

Figure SVG SHA-256 AED3FA7DAE2F77FCEFFE667502E110DE93726C27B64D05BE59CEE6D20D273017; generator SHA-256 5C254D73F24129DE00A9D0A27F4E1EDF63202C2ACF0F28F37B9317A1625AD550. Successor adds source-equation 5–6 three-vector RG cross-check; input remains explicitly conditional.

Independent Luna review identified three-vector check as valid only for c2=0; repaired and recheck pending. Also corrected adjacent-paper page locator, lecture qualifier/location, and print margins.

Successor explicitly specifies original two-point and zero-vector-momentum vertex kinematics at reviewer request; recheck pending.

## Reviewed-proof pointer successor
Author SHA 839B4EE094AC35D3BE530388029B60931BAFA084BD2909CA5E58D02330FEF25F adds only links to C62-S02 #kernel and #crosswalk, specifies the finite-dimensional unitary-representation SU(N) vectorlike massless Dirac/background-field dimensional-MS scope, and keeps Politzer's individual Landau-gauge graph coefficients as original-source inputs. C62-S02 independent math/source reviews are in book/reviews/ch62-s02-terra-mathematics.md and ch62-s02-luna-proof-sources.md. 1440/390, MathJax, local target/fragment and eight-page A4 regenerated; source-only successor recheck requested from Luna. No claim of explicit Politzer graph integration added.
