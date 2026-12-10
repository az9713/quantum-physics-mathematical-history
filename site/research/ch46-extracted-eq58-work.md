# Equation (58) text-extraction calculation

This note is conditional on the APS text extraction matching the missing original page image. Put `a = M_i^2/m^2`, `b = a+1` and define

`F_a(x) = x^3 / sqrt(x^2+a)`, `H_a(x) = asinh(x/sqrt(a)) - x/sqrt(x^2+a)` for `a>0`.

The two terms in the extracted integrand, **including** its measure `x^2 dx`, equal `(2/3)F_a'(x)-a H_a'(x)` and `(2/3)F_b'(x)-a H_b'(x)`, respectively. Their common upper cutoff tends to infinity. At zero, all terms vanish. At infinity, `F_a-F_b -> 1/2` and `H_a-H_b -> (1/2)log(b/a)`. Consequently the species integral is `K(a)=1/3-(a/2)log(1+1/a)`, and the endpoint `K(0)=1/3` follows directly from the elementary physical-species integral or continuity. `K(a)->-1/6` as `a->infinity`. Thus the extracted prefactor `pi/(4m^2)` gives `pi/(12m^2)` for the physical species but `pi/(8m^2)` for the physical species minus one asymptotically heavy auxiliary species. The text-extracted reported unregulated `pi/(6m^2)` still disagrees; this computation cannot decide whether the problem is in the original printing, extraction, or another convention.

The companion extracted Eq. (58a) has dimensionless integrand `x^2/[(x^2+a)(x^2+a+1)^(3/2)]`. At `a=0` it integrates to `1`, because the remaining integrand is `(1+x^2)^(-3/2)`, with primitive `x/sqrt(1+x^2)`. For `a>0`, it is bounded above by `x^2/(x^2+a)^(5/2)`, whose integral is `1/(3a)`. A regulator species with fixed bounded coefficient thus vanishes as `a` grows; more generally the source's `c_i/M_i^2 -> 0` removal condition controls a finite collection. This gives the extracted `J_2(0)=pi/(2m^2)` without assuming the still-unverified Eq. (58) prefactor.

`book/code/ch46-extracted-integral.py` checks four K values numerically. These steps are a mathematical check of the extracted formula, not proof that it is a faithful transcription or reconstruction of all of §5. Original source: https://doi.org/10.1103/RevModPhys.21.434 .
