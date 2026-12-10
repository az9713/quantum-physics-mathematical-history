# C37 mathematical review repairs

Original reviewed manuscript: SHA256 `36eea82674f3f79be4e764150bf12a59f410ba68366636b1fbb86b89533ea47f`.

Repaired manuscript submitted for independent recheck: SHA256 `1264049b8b3afb2be64c4d9c3f6baf4a27cc5ffc61a2e4a5f4b4bee7dbe298e8`.

Date2026-12-09. Reviewer task `/root/review_ch15_recheck` read the complete original frozen manuscript and controlling source images, and supplied the findings below. Root authorized focused repairs by this author; root did not edit C37 concurrently. No independent acceptance is claimed by this repair log.

| Finding | Repair in actual HTML/support files | Recheck target |
|---|---|---|
| Intro differentiability too weak for mixed partials | H explicitly C²; f differentiable; local existence-domain area claim | §37.1 |
| Relabelling determinant changes signed velocity, not necessarily speed | J signed velocity, absolute J speed; −1 reverses direction with unchanged speed, zero stops; invertible maps exclude zero | §37.3 eq37.6 |
| Divergence-theorem boundary hypotheses unspecified | Bounded W with compact closure in U; smooth neighborhood; support away from boundary/periodic/no-flux cases; unbounded exhaustion needs convergence and flux control | §37.3 eq37.9 |
| Energy bound described distance instead of squared distance; only positive axis described | Explicit r3²≤Q3(0)/(a2−a3) and r1 analogue; square roots; sign preservation and rationalized longitudinal bound at both poles of both extreme axes | §37.4 #top-stability |
| Endpoint k1 special functions not justified by prior global inverse; separatrix only leaves one middle pole forward | Direct inverse u=artanh(sinθ) on (−π/2,π/2), global in u; direct endpoint ODE substitution; proper π rotation R=diag(1,−1,−1) supplies positive-pole forward instability | §37.4 eq37.20 |
| Elliptic coefficient algebra too compressed | Exact multiplying ratios Dk²/A and Aκ²/D written in low/high proofs | §37.4 eq37.19; Problem37.2 |
| Invariant-density statement lacked global transport/boundary and regularity conditions | Separate C¹ local PDE from Borel integrable measure; complete onto-domain flow with compatible boundary; full pullback change-of-variables proof and weak formulation | §37.5 |
| Fixed joint level called curve without regularity | Explicit regular level qualifier and separate singular-level examples | §37.5 |
| Constant wedge basis argument assumed nonzero | Nonzero factor independence; zero tensor handled as F0 | §37.6 |
| Loop parameter removal only formal local statement | Initial labels s(r,t0)=r; bounded periodic ODE extends over compact cylinder; positive Jacobian exponential; period-one uniqueness and degree-one diffeomorphism | §37.7 |
| Finite evolution automorphism and its generator conflated | Differentiable family Φt, Φ0id; unit proof from surjectivity; derivative at0 gives derivation for D | §37.8 |
| Weighted-shift non-Hermiticity lacked domain and explicit entries | Dense invariant finite-support domain inside ℓ²; nonzero forward versus zero backward entries for each of three operators | §37.9 |
| Dito enlarged coefficient space underspecified | A_h subset E[h], only h0 coefficient in generated A0; higher coefficients arbitrary E; closure argument explicit | §37.9 |
| Constant derivative labels and subordinate sign implicit | Zc=cZ1 empty factor label; no deformed unit claim. Takhtajan first-slot subordinate bracket is opposite our middle-slot sign | §§37.5/37.9 |
| Radial homotopy patch wording too weak | Star-shaped with respect to origin, not merely a star-shaped set containing it | §37.10 eq37.48 |
| Nonplanarity inferred only from nonlinear w(v) | Exact hypothetical-plane proof using two circle branches, then two derivatives, excludes any nonzero plane normal when radius>0 | Problem37.1 |
| Estabrook source access overclaimed by collective wording | Estabrook title/metadata only; publisher abstract statement limited to Bayen–Flato and Mukunda–Sudarshan | §37.9 history and references |
| Classical extension references omitted exact original eqs | Direct sum explicitly Nambu §I p2406 eq6; multi-pair includes eq7 plus9/22–26 | §§37.6/37.10 |
| Incorrect claim that Nambu Eq12 omitted half | High-resolution original shows half is present. Author misreading removed from manuscript, ledger and handoff; correct original normalized form retained. Singular-generator parameter-count critique remains independent | §37.10, source ledger |
| Orthographic axes independently autoscaled and tangent arrows hard to see | Rebuilt SVG with common ±1.2 limits, equal box aspect and five ticks; contrasting gold arrows length1.2*velocity,headratio0.6,zorder20; caption gives initial +L2 direction | Fig37.1, code and output metadata |

Reviewer independently confirmed the source sign inconsistency in Nambu Eq62/63, the normalized Jordan quarter from Eqs68–72, both accessed preprints' explicit six-term orders and printed constants, and Takhtajan p18's inconsistent component Jacobian labels. Those source qualifications remain. This is not a claim about an unseen erratum or uncollated journal edition.

Author re-executed exact/numerical code and browser/static/print validation. Repaired state:919 MathJax containers,48 sequential tags,58 local references,53 unique HTML ids; zero MathJax/page errors, failed requests or document overflow at1440/390; zero print math crossing794px page bounds; two SVGs unclipped; six solutions all open at print and original mixed states restored. Final print31pages. Figures personally inspected after regeneration. Source and figure asset hashes are in regenerated ch37-manifest.json. Independent substantive recheck is requested before root acceptance.
