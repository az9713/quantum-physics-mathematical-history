# Gaussian line-momentum numerator bound (working lemma)

Let G be a finite graph with a full-rank loop matrix B, positive α_e and a nonnegative definite quadratic Gaussian in loop momenta of the form `Σ_e α_e |q_e(k,p)|²`, where `q_e=D_e(B_e k+r_e(p))` and D_e>0 are fixed scalar converter factors. Put β_e=α_eD_e² and H=Bᵀdiag(β)B. For one Cartesian component, the Gaussian mean of q_e is a number μ_e and its centered covariance is

`Cov(q_e,q_f) = (1/2) D_e D_f B_e H^(−1) B_fᵀ`.

The matrix `P=diag(β)^(1/2) B H^(−1) Bᵀ diag(β)^(1/2)` is an orthogonal projection: it is symmetric and P²=P. In particular `0≤P_ee≤1`, hence

`Var(q_e)≤1/(2α_e)` and `|Cov(q_e,q_f)|≤1/(2√(α_eα_f))`.

The latter follows by Cauchy–Schwarz for a covariance matrix. The sum of the squared mean line momenta weighted by α is the minimum Q of the original quadratic form. Therefore `α_e μ_e²≤Q` for every e. If the converter polynomial estimates separately establish `Q≤C_K s` on a compact external-momentum set K, then `|μ_e|≤√(C_K s/α_e)`. Wick's finite Gaussian moment formula (pair variables or leave them as means) consequently bounds any fixed product of N line-momentum components by

`C_(N,K) (1+√s)^N ∏_(i=1)^N α_(e_i)^(−1/2)`

after division by the Gaussian normalization. This bound is uniform in positive converter parameters, with constants independent of χ, and holds in any fixed Cartesian dimension with dimension-dependent constants. Finite sums bound any polynomial vertex numerator once it is expanded into line-momentum components.

The hypothesis Q≤C_K s is not automatic for arbitrary choices of D,r; it follows only after the relevant converter two-tree representation and lower bound are justified. Nor does this estimate control derivatives with respect to converter parameters, allocate momentum powers optimally among overlapping subgraphs, or prove the decorated forest power count. Those remaining requirements are essential: this is one general Gaussian numerator estimate, not a convergence or QAP theorem.
