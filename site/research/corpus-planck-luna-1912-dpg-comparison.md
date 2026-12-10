# Planck 1912 DPG proceedings version: source comparison

Updated 2026-12-09. This note records a bounded primary-source comparison, not a complete critical edition or line-by-line collation.

## Sources and inspected extent

- Primary DPG text: Max Planck, “Über die Begründung des Gesetzes der schwarzen Strahlung,” *Verhandlungen der Deutschen Physikalischen Gesellschaft* 14, no. 2 (1912), pp.113–118. I inspected the original scan page images for every printed article page, 113–118 (IA PDF leaves 129–134). Public scan item: https://archive.org/details/verhandlungen-der-deutschen-physikalischen-gesellschaft-vol-14 ; source PDF saved as `corpus-planck-luna-1912-dpg-original-scan.pdf`, SHA-256 `62A59F51D8FF32CA43B4B5590EFFEDFEC678C297D0F61BF68AAE995FF204EA7C`. This is a scan hosted by IA, not an institutional facsimile. Its associated OCR and page-number JSON are auxiliary, not substitutes for the page-image read.
- Independent bibliographic control: BBAW Planck bibliography `https://planck.bbaw.de/schriften.pdf` lists the Braunschweig 1912 offprint as extracted from *Verhandlungen* 14 (1912), issue 2, pp.113–118. This supports the manifestation and pagination. It does not establish the exact date the issue was distributed.
- Expanded related primary text: Planck, same title, *Annalen der Physik*, 4th series 37 (continuous vol.342), (1912), pp.642–656, DOI `10.1002/andp.19123420403`. I inspected all 15 original page images from the Princeton scan already held locally at `corpus-planck-luna-1912-annalen.pdf`; SHA-256 is recorded in the chapter source entry. The Annalen first page says the paper was presented as an excerpt to the DPG meeting of 12 January 1912, matching the DPG p.113 date.

The DPG volume begins with a cross-reference “Vgl. oben S.43” (see above p.43); this note has not yet reconstructed that issue-level context. Scope is Planck’s contribution itself, not all of *Verhandlungen* volume 14.

## Page-level comparison

| DPG printed page | Directly inspected content | Relation to Annalen text |
|---|---|---|
| 113 | Title/byline; “Vorgetragen in der Sitzung vom 12. Januar 1912”; introduction to the continuous-vs-discrete tension; classical oscillator energy and damping equation; quantized energy premise and natural-frequency definition. | Annalen pp.642–643 give a longer opening with the same talk date and the same tension. |
| 114 | Explicit statement that electrodynamic and statistical pictures conflict; hypothetical, provisional status of the new derivation; beginning of the physical assumptions. | Annalen pp.643–644 elaborate the same framing and assumptions. |
| 115 | Suppresses the radiation-damping term; emission only at integer multiples of `hν`; a successful emission releases the entire oscillator energy and resets it to zero; stochastic criterion introduced. | These are the central assumptions also formalized in the Annalen text. |
| 116 | No-emission/emission probability ratio proportional to exciting-wave intensity; high-intensity normalization by the Rayleigh limit; sentence stating that the detailed calculations are intended for publication soon in *Annalen der Physik*; begins the practical “emission number / accumulation time” discussion. | The explicit forward reference shows that the DPG text anticipates the fuller Annalen derivation; without a verified distribution date for the DPG issue, it does not by itself establish which printing was published first. |
| 117 | Gives total emission rate for `N` stationary oscillators, mean accumulation time, and mean number of unperturbed oscillations between emissions; uses `L=m/e²` and empirical electron/constants. | Corresponding emission/accumulation quantities and numerical order-of-magnitude discussion occur in the Annalen ending (pp.655–656). |
| 118 | Gives wavelength/temperature scale estimates; says the hypothesis leaves detailed emission waveform/wavelength count unspecified; suggests a possible electron connection as a future extension; notes real oscillators are nonlinear and interact. | The Annalen closing (p.656) likewise identifies unspecified emission details and possible electron extension. |

The DPG quantitative formulas on p.117 are, in its notation, the total event rate

`N (8π²ν²/(3c³L)) exp(−hν/(kT))`,

mean accumulation time per oscillator

`(3c³L/(8π²ν²)) exp(hν/(kT))`,

and mean intervening oscillation count (the latter time multiplied by `ν`)

`(3c³L/(8π²ν)) exp(hν/(kT))`.

These formulas are transcribed from the DPG page images. Their symbolic p.117 rate and accumulation-time relations are reconstructed below using the expanded Annalen equations and the shared threshold-emission model. I have not derived those results solely from the DPG text’s compressed normalization argument, nor independently recomputed the p.118 numerical wavelength/temperature estimates. The Annalen review does not imply independent proof of every typographical or numerical detail in the DPG printing.

## Bounded historical conclusion

The DPG contribution is a short original proceedings version of the 1912 argument, not a mere bibliographic duplicate: it records the premises and emission rule and already includes emission/accumulation estimates. It itself says its detailed calculations are forthcoming in *Annalen der Physik*, so the DPG text anticipates the fuller derivation. The date on which the DPG issue was distributed has not been established here, so this statement does not establish publication precedence. The Annalen version is materially longer and supplies the Fourier-response, statistical-balance, and quantitative derivations developed in the main C01-S01 text. Their opening vocabulary and model assumptions closely correspond, and their meeting attribution matches. No claim is made that all wording, notation, or equations are identical across the two manifestations; a diplomatic line-by-line collation remains out of scope.

## Open source/proof obligations

1. Reconstruct the issue context referenced as p.43, if it affects interpretation of this contribution.
2. If needed, derive p.117 solely from the DPG text’s compressed high-intensity normalization and independently recompute its p.118 numerical estimates and units; the present symbolic reconstruction uses the expanded Annalen equations.
3. Compare the full Annalen equation sequence with each DPG statement if a sentence-level or equation-level version history is later needed.
4. Continue other 1912 sources, including the February paper, without treating this DPG/Annalen pair as Planck’s complete 1912 quantum-relevant output.


## Reconstruction of the DPG p.117 rate (modern cross-version algebra)

The DPG printing gives its p.117 rate and accumulation-time formulas without the intermediate derivation. They can be reconstructed from the DPG rules using the expanded Annalen equations, whose model assumptions agree in the inspected passages. Let \(\epsilon=h\nu\), \(x=\epsilon/(k_BT)\), \(\mathfrak S\) be the exciting spectral intensity, and \(\eta\) the probability of emission at a threshold. The no-emission/emission ratio is \((1-\eta)/\eta=p\mathfrak S\). One energy element is absorbed in \(\tau_1=4L\epsilon/\mathfrak S\), from Annalen (18), (28), so the source’s fixed conditional emission probability at successive thresholds gives a geometric waiting count with mean \(1/\eta\), mean waiting time \(\tau_1/\eta\), and per-oscillator event rate \(\eta/\tau_1\).

Annalen (22) gives \(\bar U=\epsilon(p\mathfrak S+1/2)\). The thermal energy in (25) is \(\bar U=\epsilon(1/2+1/(e^x-1))\); thus \(p\mathfrak S=1/(e^x-1)\) and \(\eta=1-e^{-x}\). The high-intensity Rayleigh normalization (23) gives \(p=3c^3/(32\pi^2\nu^2\epsilon)\). Therefore

\[N\frac{\eta}{\tau_1}=N\frac{\eta\mathfrak S}{4L\epsilon}=N\frac{8\pi^2\nu^2}{3c^3L}e^{-x},\]

which is the DPG p.117 total emission rate. Its mean accumulation time and oscillation count follow as

\[\frac{\tau_1}{\eta}=4L\epsilon p e^x=\frac{3c^3L}{8\pi^2\nu^2}e^x,\qquad \nu\frac{\tau_1}{\eta}=\frac{3c^3L}{8\pi^2\nu}e^x.\]

This is a cross-version reconstruction, not an assertion that the DPG printing contains Annalen’s derivation, nor a proof of a physical oscillator’s microscopic emission dynamics. It uses Planck’s phenomenological balance rule and high-intensity calibration.
