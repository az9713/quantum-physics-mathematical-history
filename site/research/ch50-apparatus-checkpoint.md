# C50 apparatus reconstruction checkpoint

## Candidate state

The reviewed C50 chapter remains byte-identical at SHA-256 `82ea283f6de5d49417cd0c6181ebfab53b0f3835c3c98f3ca0caf5bec778d871`. This checkpoint adds a chapter-specific research derivation and reproducible contrast calculation without changing that frozen HTML.

## New author artifacts

- `ch50-apparatus-reconstruction.md` derives the symmetric-acceptance two-analyzer count model and inverts (R=(A+B)/(A-B)). It establishes that the source-reported geometry prediction (R=2.00) implies (B/A=1/3), then proves non-identifiability by constructing two distinct strictly positive normalized angular acceptance densities with the same contrast moment.
- `ch50-apparatus-check.py` computes and asserts the ratio inversion, constructive non-identifiability example, equal-arm effective-analyzer approximation, and previously computed 82° point-model comparison.
- `ch50-apparatus-check.json` is the script output.
- `ch50-source-ledger.json` now records this partial result and keeps the full apparatus integration as unclosed.
- `ch50-gamma-calibration.md` derives the Co-60 finite-spin orientation and even alignment moments and writes the cascade/detector response integral. It proves the sign ambiguity and records which primary-source and apparatus inputs are still missing.
- `ch50-gamma-calibration-check.py` and its JSON output execute symmetry and limiting checks for those finite-spin sums; they do not fit the historical gamma data.

## Direct source boundary

Original Wu–Shaknov p. 136 was visually inspected. It supplies a schematic and several dimensions/acceptance facts, including the 8 mm source capsule, 6 inch lead block, 3/4 inch channel, sub-3° beam spread, 3/8 inch by 1 inch scatterers, approximately 40% longitudinal absorption, less than 15% multiple scattering, a 43° counter aperture at the 20%-absorption point, mean angle near 82°, four azimuths, and detector exchange. It does not tabulate the full source/scatter-point distributions, ray-by-ray attenuation paths, detector response/threshold curves, or detailed active-volume acceptances. Therefore the source-specific 2.00 integral remains underdetermined by the inspected page.

## Checks

Ran `python book/research/ch50-apparatus-check.py`; assertions passed. Output: `B/A=0.3333333333333333` for 2.00; measured central 2.04 maps to 0.34210526315789475 under the same symmetric model; `sqrt(1/3)=0.5773502691896257` only under the extra identical-arm approximation; the previously computed point model yields 2.8353092888703184 at its 82° input. Two distinct positive angular densities both have mean `cos(varphi)=5/6` and, with `mu1*mu2=2/5`, produce `B/A=1/3`; script proves exact density lower bounds `1/(22 pi)` and `1/(44 pi)`. No finite-geometry response was fitted.

The original page, script output and derivation are scoped to the chapter. The 1953 cobalt-orientation calibration and original detailed finite-geometry calculation remain separate open tasks. C51 HTML is held at `1eae23f8170564e5307b12dbec66ddcc41d0ec6f14f05522cfd6f4272d88b38a`; Terra36 independently passed its Appendix II bounded proof and print-background repair.
