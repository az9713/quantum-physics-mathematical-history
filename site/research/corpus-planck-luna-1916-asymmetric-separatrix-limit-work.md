# Planck 1916 §14: boundary behavior at the intermediate-axis separatrix

Updated 2026-12-09. This is a local analytic limit of the derived §14 phase-volume coordinates, not a reconstruction of the full nonlinear Euler-top flow. It applies to `J>K>L>0` and either regular region adjoining the intermediate-axis separatrix; the chapter HTML is under a temporary navigation hold and is not modified here.

## The separatrix as a limit of the elliptic boundary function

In the selected sector of the chapter, set

    U=u'=a-c>0,    V=v'=b-a>0,
    I(U,V)=integral_0^(pi/2) sqrt(U+V sin^2(epsilon)) d epsilon,
    g=p[I(U,V)-sqrt(V)].

The intermediate-axis separatrix is `U=0`, with `V>0`; here `a=c` and `g=0`. For the complementary sector, the same statement holds with `U=c-a` and `V=b-c`, using the same `I` and `g` construction. These are limits from the regular interiors, not evaluations of the singular Euler-top chart itself.

Put `delta=sqrt(U/V)` and rescale the integral:

    I(U,V)=sqrt(V) integral_0^(pi/2) sqrt(sin^2(epsilon)+delta^2) d epsilon.

Differentiate with respect to `U` for `U>0`:

    partial_U I = (1/(2 sqrt(V))) J(delta),
    J(delta)=integral_0^(pi/2) d epsilon/sqrt(sin^2(epsilon)+delta^2).

With `k=1/sqrt(1+delta^2)`, `J(delta)=K(k)/sqrt(1+delta^2)`, where `K` is the complete elliptic integral of the first kind and `k'=sqrt(1-k^2)=delta/sqrt(1+delta^2)`. Substituting `t=tan x` in `K(k)=integral_0^(pi/2) dx/sqrt(sin^2(x)+k'^2 cos^2(x))` gives the exact form

    K(k)=integral_0^infinity dt/[sqrt(1+t^2) sqrt(t^2+k'^2)].

Split at `t=1`. On `[0,1]`, write `1/sqrt(1+t^2)=1+[1/sqrt(1+t^2)-1]`. The first term integrates to `asinh(1/k')=log(2/k')+O(k'^2)`. In the second term, replacing `1/sqrt(t^2+k'^2)` by `1/t` incurs `O(k'^2 log(1/k'))`, since the bracket is `O(t^2)` near zero. Its limiting integral is

    integral_0^1 [1/sqrt(1+t^2)-1] dt/t
      = -2 log cosh(asinh(1)/2)=log[2/(sqrt(2)+1)].

On `[1,infinity)`, replacing `1/sqrt(t^2+k'^2)` by `1/t` incurs `O(k'^2)` by the `O(k'^2/t^3)` difference and the integrable factor `1/sqrt(1+t^2)`. The limiting integral is

    integral_1^infinity dt/[t sqrt(1+t^2)] = log(sqrt(2)+1).

The two constants sum to `log 2`, which with `log(2/k')` yields `log(4/k')`. Therefore

    J(delta)=log(4/delta)+O(delta^2 log(1/delta)).

Therefore

    partial_U I = [1/(2 sqrt(V))]log(4 sqrt(V/U))
                    + O(U log(V/U)/V^(3/2)).

Integrate from 0 to U and use `I(0,V)=sqrt(V)`. Because `integral_0^U log(4 sqrt(V/s)) ds = U[log(4 sqrt(V/U))+1/2]`, this gives

    I(U,V)=sqrt(V)+ U/(2 sqrt(V))
              [log(4 sqrt(V/U))+1/2]
              + O(U^2/V^(3/2) log(V/U)).

The integrated remainder is `O(U^2/V^(3/2) log(V/U))`. Consequently

    g = p U/(2 sqrt(V))
            [log(4 sqrt(V/U))+1/2]
            + O(p U^2/V^(3/2) log(V/U)),

so `g -> 0` continuously but its derivative in the transverse `U` direction grows logarithmically, with the derivative expansion stated above.

## Phase-volume consequence

For either adjacent regular sector, the local phase measure has the kernel

    dG = C dU dV integral_0^(pi/2)
              d epsilon/sqrt(U+V sin^2(epsilon)),

with a finite positive constant `C` (for the two top sectors above, `C=8 pi^2/C0`). At fixed `V>0`, the density grows like `C log(4 sqrt(V/U))/sqrt(V)` as `U->0+`. This divergence is locally integrable because `integral_0^eta log(1/U)dU` is finite. Thus the regular phase volume can approach the separatrix with finite measure even though its density in these coordinates diverges.

This limit alone proves neither the time-dependent stability exponents nor a global continuation or invariant measure on the separatrix. Planck's p.410 description identifies the K-axis steady rotation as unstable and mentions the limiting perturbed motion; the explicit nonlinear trajectories and matching of adjacent regions remain separate work. The axis where both `U,V` vanish is a lower-dimensional singular endpoint and is not covered by the fixed-`V>0` asymptotic.
