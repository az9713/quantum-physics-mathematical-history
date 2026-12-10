# C23 independent findings: author repair report

Repaired HTML SHA256: `1916fe9056022c95cdcca570beb01a8dc10908443e60502372878d97b0c76011`.

Status: all routed findings repaired and author checks passed; independent substantive recheck requested, not self-accepted. Independent report files remain owned by their reviewers.

| Finding | Actual saved repair |
|---|---|
| Pointer correlations falsely said to invalidate fixed marginal RMS formulas | `#pointer-model` now covers correlated Schwartz inputs. Exact pointer-only noise/disturbance operators, partial-Fourier exponential realization, integration-by-parts uncertainty proof and countable-mixture extension are supplied. Biased raw RMS values are distinguished from centered variances. Independence is required only for the specialized conditional multiplier formula. |
| Record/A tensor order and infinite record overreach | The finite interaction construction explicitly has finitely many records, finite A, record-first initial embedding and full orthonormal-basis unitary extension. No arbitrary countable isometry unitary-extension theorem claimed. |
| Sorting/communication overstatement | Local selection at A is distinguished from sorting B's record. An explicit correlated-bit example and positive-effect orthogonality argument show that known orthogonal labels may be locally inferred; this cannot signal the freely chosen programme. The noisy-Bell solution is corrected consistently. |
| Division by zero and zero remainder | The steering proof divides only for S_N>0, proves that such partial sums are eventually positive, takes their monotone limit, and handles w=1 by positivity plus zero trace rather than normalizing a zero operator. |
| Wrong weight normalization wording | The countable example explicitly has sum lambda_j=sum|phi_j|²=1; its Schmidt weights are not themselves squared. The inverse form diverges and truncation probabilities tend to zero as before. |
| Hermitian matching missing its hypothesis | Finite positive Schmidt support and Hermitian M now precede the full weighted adjoint/commutator proof; M=iI explicitly disproves the unrestricted statement. |
| Transfer combined conjugation and reversal | The polynomial transfer is complex linear and order reversing, with a worked i[X,P] sign check. The original unreversed/conjugated-coefficient prescription for Hermitian expressions is identified as a separate equivalent alternative, never an additional operation. |
| Source characteristic-number convention | Cambridge1935 p557 f=Lambda Kf is explicitly mapped to Lambda=1/lambda_Schmidt; nullspace convention is distinguished. |
| Original continuous and ensemble scope | Sharp x′=d,p′=0 specialization is explicit. Cambridge1936 p449 linearly-independent constituent theorem is distinguished from the proved maximum over arbitrary ensembles. |
| Original oscillator was three dimensional | German pp809–811 were re-inspected. Its h convention is explained using p809fn1. Three ground factors give energy3hbar omega/2; the classical radius constraint and normalized Maxwell radial tail are derived step by step. The existing erfc(1) is retained and explicitly identified as the1D variant. |
| Setting independence wording | The detection-selection exercise makes the source distribution setting independent while response/detection functions depend on the local actual setting and shared source variables. The complete local model remains explicit. |
| Rate denominator | R0>0 is explicitly required before its rate-normalized equation. |

Executed `book/code/ch23_repair_checks.py`: exact complex transfer and counterexample, weighted Hermitian criterion and iI obstruction, record-first reset-unitary construction, initial zero partial sums/unit-weight remainder, countable normalization, and locally inferred correlated bit. Numerical tests compare two correlated Schwartz states with identical pointer marginal and opposite X-Pi covariance; both yield the same RMS values. The original3D radial density normalizes to1 within2.3e-16; its derived outside probability is0.11161022509471259, with quadrature-versus-formula discrepancy2.8e-17. These are author checks, not independent acceptance.

Original `ch23_compute.py` passed again on this exact hash. Actual Chrome159 checks passed at1440/390, all510 math expressions rendered without errors/document overflow,79local links resolved, both SVG bounding boxes fit,36-page print solutions were visible and original details states restored. Source/result/equation/notation/figure ledgers and handoff hashes were synchronized. Required new source claims are supported by actually re-viewed controlling images; no private correspondence or full-corpus acceptance has been added.
