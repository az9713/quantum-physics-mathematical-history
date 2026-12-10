"""Record C17 proof/source/notation manifests, not manuscript prose."""
from pathlib import Path
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parents[1]
html = ROOT / "chapters" / "ch17.html"
equations = [
    ("Rotated two-state outcome", "Finite normalized pure state; Born postulate", "Exact model consequence"),
    ("Complete-basis transformation", "Complete orthonormal bases; ell2 coordinates", "Exact theorem"),
    ("Two orthogonality identities", "Complete bases; Cauchy-Schwarz convergence", "Exact theorem"),
    ("Amplitude composition", "Complete intermediate orthonormal basis", "Exact theorem"),
    ("Transported operator and domain", "Unitary onto V; densely defined A", "Definition"),
    ("Adjoint domain transport", "Same hypotheses; full adjoint test", "Exact theorem"),
    ("Spectral projection invariance", "Self-adjoint A; C14 spectral theorem", "Exact theorem"),
    ("Diagonal operator domain", "Real diagonal multiplier; weighted ell2", "Exact realization"),
    ("Boundary-phase momentum transport", "AC functions, L2 derivative, twisted boundary", "Exact realization"),
    ("Interference cross terms", "Finite sums; direct coherent process", "Exact algebra"),
    ("Nonunitary similarity counterexample", "C2 fixed Euclidean metric", "Exact counterexample"),
    ("Physical Fourier kernel", "Schwartz absolute integral; L2 extension C14", "Exact model"),
    ("Gaussian regularized completeness", "epsilon>0; S(R2) test pairing", "Exact theorem"),
    ("Test limit and quantitative bound", "S(R2); integrable derivative supremum", "Exact bound"),
    ("Delta-square divergence", "Nonnegative compact smooth test nonzero at0", "Exact counterexample"),
    ("Fourier operator transport", "Full weighted/weak derivative domains C14", "Exact realization"),
    ("Hermite wave-sequence map", "C13 Hermite completeness", "Exact model"),
    ("Weak Hermite kernel completeness", "Product L2 test pairing; norm limit", "Exact theorem"),
    ("Mixed block unitary", "C directsum L2; normalized g", "Exact model"),
    ("Four mixed kernels", "Delta denotes identity; rank-one terms bounded", "Exact model"),
    ("Reference measure reweighting", "0<w<infinity a.e.; nu=w*mu", "Exact theorem"),
    ("Two-channel energy transform", "Free line particle; E>0; counting signs+dE", "Exact model"),
    ("Nonlinear point coordinate unitary", "F=ell*sinh(x/ell); flat dx,dy", "Exact model"),
    ("Old observables in new coordinates", "Cc infinity common core; chain rule", "Exact model"),
    ("New self-adjoint pair domains", "Pi=V inverse P_y V; Q real multiplication", "Exact realization"),
    ("Symmetric derivative momentum", "Core action plus transported closure", "Exact model"),
    ("Incompatible global quantization axioms", "Polynomial assignment; common invariant test domain", "No-go hypothesis"),
    ("Normal-order identities", "[X,P]=i hbar on invariant domain", "Exact algebra"),
    ("First quartic prescription", "Cubic power and Poisson rule hypotheses", "Exact conditional algebra"),
    ("Products of forced cubic operators", "Common invariant domain", "Exact algebra"),
    ("Inconsistent second quartic prescription", "Same hypotheses; differs hbar squared/3", "Exact contradiction"),
    ("Jordan ordered exponential realization", "Finite oscillator vectors; epsilon=-i hbar", "Exact model; not general convergence"),
    ("Original eigenkernel equation", "Source formal equation; concrete free/oscillator repairs", "Historical formula and proved models"),
    ("Moving frame generator", "Finite-dimensional C1 unitary and continuous Hermitian H", "Exact theorem"),
    ("Finite moment-to-Born rule", "Specified finite support plus moment postulate", "Exact conditional theorem"),
    ("Jordan conjugate differential equations", "Original written order; explicit Fourier solution only", "Historical/formal generality; exact example"),
    ("Eigenvector commutator obstruction", "SA B; vector in both AB and BA domains", "Exact theorem"),
    ("Finite Fourier and clock-shift", "Finite N; geometric sum", "Exact model"),
]
assert len(equations) == 38
data = []
for i, (name, domain, category) in enumerate(equations, 1):
    data.append({"id": f"C17-E{i:02d}", "equation": f"17.{i}",
                 "statement": name, "hypotheses_domain": domain,
                 "category": category,
                 "proof_status": "Argument written in HTML; independent review pending"})
(ROOT / "research" / "ch17-equation-claims.json").write_text(
    json.dumps(data, indent=2), encoding="utf-8")
plan = {
    "chapter": "C17", "owner": "author_ch17",
    "status": "Authored full selected theorem scope; awaiting independent reviews",
    "file": "chapters/ch17.html",
    "sha256": hashlib.sha256(html.read_bytes()).hexdigest(),
    "equation_count": len(equations), "solved_problems": 6,
    "additional_derived_statements": [
        {"id":"C17-R05", "anchor":"similarity-hermiticity",
         "statement":"Finite invertible b preserves all Hermitian matrices iff b*b=kappa I, kappa>0; matrix-unit necessity and sufficiency proved",
         "category":"exact finite theorem", "review":"independent recheck pending"},
        {"id":"C17-R06", "anchor":"transformed-kinetic",
         "statement":"Full transported H2 kinetic domain, second-order expression, sinh coefficients, graph extension, separate L2 terms and positivity",
         "category":"exact realization", "review":"independent recheck pending"},
        {"id":"C17-S515", "anchor":"jordan-point-source",
         "statement":"Literal Jordan515 equation3 gives minus in inverse, printed6 has plus; derive symmetric one-variable momentum from original4 and correct rearrangement",
         "category":"original formula comparison plus exact model derivation", "review":"independent recheck pending"},
        {"id":"C17-S516", "anchor":"jordan-ordered-exponential",
         "statement":"Source singular contradiction invokes canonical alpha reciprocal; ladder range excludes vacuum so source cancellation unavailable; complex inverse-range counterexample",
         "category":"source distinction and exact operator counterexample", "review":"independent recheck pending"},
        {"id":"C17-SCONVENTIONS", "anchor":"jordan-phase-conventions",
         "statement":"JN coordinate-momentum inverse phase, J27I momentum-coordinate forward phase, J27II pair-label plus phase; literal source correction and half-scale/sign spin matrices",
         "category":"source convention reconstruction", "review":"independent recheck pending"}
    ],
    "results": [
        {"id":"C17-R01", "anchor":"basis-theorem",
         "claim":"Complete orthonormal coordinate maps are unitary onto, with both normalization identities and amplitude composition",
         "category":"exact theorem", "boundary":"Incomplete isometry need not be onto"},
        {"id":"C17-R02", "anchor":"domain-theorem",
         "claim":"Unitary transport preserves adjoint/self-adjoint domains, closedness, actual product domains and spectral probabilities",
         "category":"exact theorem conditional on C14 spectral theorem",
         "boundary":"Not an unrestricted unbounded sum/product SA theorem or CCR uniqueness theorem"},
        {"id":"C17-R03", "anchor":"delta-kernel",
         "claim":"Physical Fourier kernel completeness on S(R2) by Gaussian regulator with explicit error bound",
         "category":"exact theorem", "boundary":"No ordinary delta square, pointwise delta or normalized plane wave"},
        {"id":"C17-R04", "anchor":"polynomial-obstruction",
         "claim":"No global polynomial assignment with displayed cubic powers and full Dirac commutator-Poisson rule",
         "category":"exact algebraic counterexample", "boundary":"Not a no-go for restricted quadratic quantization or unitary conjugation"}
    ],
    "dependencies": [
        {"chapter":"C12","anchors":["canonical-transformations","trace-obstruction","bounded-obstruction","born-jordan-ordering"],"used":"Actual canonical algebra, finite obstruction, ordering distinction"},
        {"chapter":"C13","anchors":["hermite-completeness","matrices"],"used":"Actual normalized complete oscillator modes"},
        {"chapter":"C14","anchors":["geometry","spectral-theorem","spectral-probabilities","plancherel-theorem","differential-realization","energy-channels","representations","trace"],"used":"Actual proved spectral/Fourier/domain framework; not planned theorem"},
        {"chapter":"C16","anchor":"finite-channels","used":"Conditional velocity-normalized channel link only; model hypotheses remain C16","status":"Author communicated actual stable theorem; independent acceptance not presumed"}
    ],
    "interfaces": ["unitary-domain","domain-theorem","born-postulate","fourier-kernel","amplitude-vs-probability","measure","dirac-kernel-route","dirac-probability-route"],
    "notation": {
        "inner_product":"conjugate-linear first, linear second",
        "U_mn":"<f_m,e_n>, old to new coefficients",
        "A_V":"V A V inverse, domain V D(A)",
        "Fourier":"(2pi hbar)^(-1/2) exp(-ipx/hbar), dx->dp",
        "epsilon_source":"Jordan h/(2pi i)=-i hbar; distinct from positive Gaussian regulator epsilon",
        "energy_channels":"sign counting sum and dE; eta_s=sqrt(m/abs(p)) psi_tilde(p_s)",
        "mixed_measure":"Counting at separate b plus Lebesgue dx",
        "probability":"State outcome measure distinct from arbitrary reference measure",
        "units":"Physical x length, p momentum, E energy; figure coordinates dimensionless",
        "oscillator_scale":"ell=sqrt(hbar/(m omega)) for the physical oscillator identification",
        "source_spin":"rho_J=sigma_x/2, sigma_J=-sigma_y/2, tau_J=sigma_z/2; components measured in hbar",
        "sinh_kinetic":"a=sqrt(1+y^2/ell^2); domain V_F H2(dx), not assumed flat H2(dy)",
        "similarity_scale":"b*b=kappa I preserves all finite Hermitian matrices; b normalized unitary only if kappa=1"
    },
    "source_ledger":"research/ch17-source-claims.json",
    "equation_ledger":"research/ch17-equation-claims.json",
    "later_obligations":"research/ch17-remaining-corpus-work.json",
    "figures":"code/ch17-results.json",
    "checks":"research/ch17-validation.json",
    "review": {"mathematics":"pending root routing to different model",
               "history":"pending root routing to different model",
               "author_checks":"Supplementary, not independent acceptance"},
    "corpus_claim":"No complete lifetime/broader quantum corpus claim"
}
repair_path = ROOT / "research" / "ch17-review-response.json"
if repair_path.exists():
    repair = json.loads(repair_path.read_text(encoding="utf-8"))
    if repair["html_sha256"] == plan["sha256"]:
        plan["review"]["mathematics"] = repair["independent_mathematics"]
        plan["review"]["history"] = repair["independent_history"]
        plan["review_response"] = "research/ch17-review-response.json"
        plan["status"] = "Author repairs and actual independent mathematical recheck passed; separate historical acceptance remains explicit"
        for claim in data:
            claim["proof_status"] = "Argument independently mathematically reviewed PASS at matching frozen HTML hash; scope in reviews/ch17-mathematics.md"
        for claim in plan["additional_derived_statements"]:
            claim["review"] = "Actual independent mathematical/source repair recheck PASS at matching HTML hash; separate history scope retained"
        (ROOT / "research" / "ch17-equation-claims.json").write_text(
            json.dumps(data, indent=2), encoding="utf-8")
(ROOT / "research" / "ch17-plan.json").write_text(
    json.dumps(plan, indent=2), encoding="utf-8")
print(json.dumps({"sha256": plan["sha256"], "equations": len(equations)}, indent=2))
