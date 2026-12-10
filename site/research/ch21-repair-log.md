# C21 independent-review repairs

Initial reviewed HTML: 284e7c74274d7c4677f1206fe9c41c4be208e42d3dce56129f65f9a5f79d7db6. Reviewer /root/review_ch26_math supplied book/reviews/ch21-mathematics.md and an independently executed checker. Historical reviewer /root/review_ch25_bose_history is checking the repaired text. Author repair is not independent acceptance.

Repaired HTML: **eda39711a0e69163f694856f0a2ecdd5d31cef49b13e475dbd0da913fb4463bf**.

## Mathematical corrections

1. The two-momentum loss inverse now separates P2>0 from P2=0. Its small-loss absolute derivative diverges while the relative condition number tends to one. For P2>0 the upper-end absolute derivative diverges; for P2=0 it tends to −1, although relative sensitivity diverges. A real squared inverse outside the allowed domain is not enough: negative E2 is excluded.
2. Direction ordering is tested on the joint admissible parameter set. Overlapping marginal intervals alone do not imply ambiguity. The shared-field example p1=2B,p2=B explicitly demonstrates this.
3. The untruncated Gaussian nonlinear-variance comparison is removed. The text explains the divergent second moment near zero sagitta. The replacement has four independent equiprobable signs passed through the covariance Cholesky factor, all sixteen outcomes enumerated exactly. The population covariance is checked numerically and proved from independence. The finite nonlinear variance is 4.791384771469026 versus the linear 4.780240735297845, matching the reviewer's independent enumeration. All support lies inside the physical inverse domain.
4. The variance remainder follows from Cauchy–Schwarz. Solution2 gives every radius/angle second derivative, the Hessian product formula, entrywise bounds on the whole support, uniform remainder below0.200559 MeV/c, and conservative population variance-error bound below0.918 (MeV/c)^2. No Monte Carlo population conclusion remains.
5. Droplet response now specifies independent Bernoulli thinning, an independent Poisson background and positive track length. Its generating function proves the count law; n=0, zero mean and constrained maximum-likelihood boundaries are handled. The interior information formula excludes zero mean.
6. The collision impulse explicitly uses a nonrelativistic projectile and instantaneous Coulomb field, a frozen free target and a small-displacement condition. The longitudinal leading impulse vanishes by oddness. The selected nonrelativistic v^4 range law is derived explicitly and its endpoint extrapolation qualified. Stopping power is continuous and positive on its stated energy interval.
7. Scattering azimuth is uniformly distributed. The sagitta-noise calculation uses signed midpoint-minus-half-endpoints displacement, giving κ≈−8s/L² for fixed L. It does not infer a folded-absolute-value variance.
8. Stationary and axial degeneracies, p_perp in the unit conversion, positive measured lengths, a unit nongrazing plate normal, common field/charge in ratios and calibrated B with radius are explicit. Mean-loss omitted energy and omitted fraction are separated. Exactly massless two-body kinematics requires A>B for a nonzero outgoing neutral energy; small nonzero mass uses the full formula.

## Original-source and figure corrections

1. Original AN36 p267 was re-inspected. The final 7900G count is21, not10; the final4500G mean energy is170, not177. The nine counts sum146+81=227, matching the original prose. All18 plotted observed/calculated points and nine labels were regenerated from corrected inputs. Orange n=16 moved to offset(−34,6) and the actual final PNG was inspected without point-label overlap.
2. AN36 selection says another shower member could have operated the lower counter; it does not identify the actual trigger member. NA37's four high-loss cases are isolated cases. Roughly5% concerns serious gas distortions, not all visible distortion.
3. A33's quantitative comparison is added: the unit-charge reconstructed38MeV/.6cm≈63MeV/cm versus electron mean≈35MeV/cm, with the paper's uncertainty premise and charge-squared comparison. The text explicitly states that the reconstructed loss itself scales approximately as z at fixed rigidity geometry, so the unit-charge number alone cannot prove z<2. No new confidence interval is asserted.
4. NA37 footnote6's m≲50me rough kinetic correction is stated with the independently derived remainder. SS37's track is clearly visible for7cm; the letter's signed date is distinguished from the publisher's receipt metadata.

## Verification after repair

ch21_checks.py passes19 checks, including the exact bounded-input population covariance. Source/table, figures, analytic remainder and population outputs are saved in ch21-checks.json. ch21_validate.py is rerun on the repaired hash with actual1440/390 Chrome, MathJax awaited, print solutions opened/restored and SVG bounds checked. Updated counts/page bounds and hashes are authoritative in ch21-validation.json and ch21-manifest.json. The older Gaussian outputs in obsolete checkpoint history are superseded; current code/JSON/manuscript use only bounded enumeration.

All source-access limits from the original handoff remain: uninspected CPP erratum text, qualified Lattes retyping versus original figure mosaics, partial1935 Yukawa reproduction and manuscript/final-print distinctions. No later source gap was disguised as repaired or accepted. C33 independent source/proof work is checkpointed separately and will resume after this repair freeze.
