from __future__ import annotations

"""Finite-spin, dominant-E2 cascade illustration for C50.

This is a transparent forward model, not a fit to the 1957 apparatus.  It uses
the evaluated 60Co -> 60Ni main beta branch and the E2-dominant 4+ -> 2+ -> 0+
cascade; the weak 347.14-keV competing branch and nonzero internal conversion are omitted, as is the small evaluated M3 admixture in the 1173-keV line.
"""

import csv
import hashlib
import json
import math
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "book" / "research"


def cg2_max(j1: int, m1: int, j2: int, m2: int) -> float:
    """Squared maximal-coupling CG coefficient, J=j1+j2, M=m1+m2."""
    J, M = j1 + j2, m1 + m2
    if abs(m1) > j1 or abs(m2) > j2 or abs(M) > J:
        return 0.0
    numerator = math.comb(2 * j1, j1 + m1) * math.comb(2 * j2, j2 + m2)
    return numerator / math.comb(2 * J, J + M)


def wigner_small_d(j: int, mp: int, m: int, theta: float) -> float:
    """Real Wigner d^j_{mp,m}(theta), integer j,m,mp."""
    c, s = math.cos(theta / 2), math.sin(theta / 2)
    pref = math.sqrt(
        math.factorial(j + mp) * math.factorial(j - mp)
        * math.factorial(j + m) * math.factorial(j - m)
    )
    total = 0.0
    for k in range(2 * j + 1):
        den = (
            math.factorial(j + m - k) if j + m - k >= 0 else 0,
            math.factorial(k),
            math.factorial(j - k - mp) if j - k - mp >= 0 else 0,
            math.factorial(k - m + mp) if k - m + mp >= 0 else 0,
        )
        if not all(den):
            continue
        pc = 2 * j + m - mp - 2 * k
        ps = 2 * k - m + mp
        if pc < 0 or ps < 0:
            continue
        sign_power = k - mp + m
        total += ((-1.0) ** sign_power) * c**pc * s**ps / math.prod(den)
    return pref * total


def thermal_parent(x: float) -> dict[int, float]:
    weights = {M: math.exp(x * M) for M in range(-5, 6)}
    z = sum(weights.values())
    return {M: val / z for M, val in weights.items()}


def beta_trace_to_4(p5: dict[int, float]) -> dict[int, float]:
    """Trace unobserved rank-one allowed-GT lepton spin from 5 -> 4 + 1."""
    out = {m: 0.0 for m in range(-4, 5)}
    for m in range(-4, 5):
        for q in (-1, 0, 1):
            M = m + q
            if M in p5:
                out[m] += p5[M] * cg2_max(4, m, 1, q)
    return out


def e2_trace_to_2(p4: dict[int, float]) -> dict[int, float]:
    """Trace the unobserved L=2 photon from the first 4 -> 2 E2 step."""
    out = {m: 0.0 for m in range(-2, 3)}
    for mi, pop in p4.items():
        for mf in range(-2, 3):
            q = mi - mf
            if abs(q) <= 2:
                out[mf] += pop * cg2_max(2, mf, 2, q)
    return out


def e2_density(mu: float, pops: dict[int, float], Ji: int, Jf: int) -> float:
    """Normalized E2 photon density per steradian from a diagonal Ji ensemble."""
    theta = math.acos(max(-1.0, min(1.0, mu)))
    L = 2
    total = 0.0
    for mi, pop in pops.items():
        for mf in range(-Jf, Jf + 1):
            q = mi - mf
            if abs(q) > L:
                continue
            amp2 = cg2_max(Jf, mf, L, q)
            for lam in (-1, 1):
                total += pop * amp2 * wigner_small_d(L, q, lam, theta) ** 2
    return (2 * L + 1) * total / (8 * math.pi)


def cascade(x: float) -> tuple[dict[int, float], dict[int, float], float]:
    p5 = thermal_parent(x)
    p4 = beta_trace_to_4(p5)
    p2 = e2_trace_to_2(p4)
    orient = sum(m * p for m, p in p5.items()) / 5
    return p4, p2, orient


def main() -> None:
    xs = np.linspace(-3.0, 3.0, 61)
    mus = np.linspace(-1.0, 1.0, 201)
    rows = []
    checks: dict[str, bool] = {
        "cg_max_rows_normalized": True,
        "beta_partial_trace_normalized": True,
        "gamma_partial_trace_normalized": True,
        "line_densities_normalized": True,
        "compact_rank2_rank4_identity": True,
        "two_e2_line_distributions_equal": True,
        "nonnegative_densities": True,
        "even_gamma_under_field_reversal": True,
        "isotropic_at_zero_field": True,
    }
    beta_rows = []
    for M in range(-5, 6):
        beta_rows.append(sum(cg2_max(4, m, 1, M - m) for m in range(-4, 5) if abs(M-m) <= 1))
    checks["cg_max_rows_normalized"] = all(abs(x - 1.0) < 1e-14 for x in beta_rows)

    cache = {}
    for x in xs:
        p4, p2, pol = cascade(float(x))
        p5=thermal_parent(float(x))
        q2=sum(p*(3*M*M-30)/45 for M,p in p5.items())
        q4=sum(p*(35*M**4-875*M*M+2520)/2520 for M,p in p5.items())
        checks["beta_partial_trace_normalized"] &= abs(sum(p4.values()) - 1.0) < 1e-12
        checks["gamma_partial_trace_normalized"] &= abs(sum(p2.values()) - 1.0) < 1e-12
        w1173 = np.array([e2_density(float(mu), p4, 4, 2) for mu in mus])
        w1332 = np.array([e2_density(float(mu), p2, 2, 0) for mu in mus])
        checks["two_e2_line_distributions_equal"] &= bool(np.max(np.abs(w1173-w1332)) < 2e-12)
        for mu,direct in zip(mus,w1173):
            p2leg=(3*mu*mu-1)/2
            p4leg=(35*mu**4-30*mu*mu+3)/8
            compact=(1-5*q2*p2leg/7-2*q4*p4leg/7)/(4*math.pi)
            checks["compact_rank2_rank4_identity"] &= abs(float(direct)-compact)<2e-12
        for w in (w1173, w1332):
            integral = 2 * math.pi * np.trapezoid(w, mus)
            checks["line_densities_normalized"] &= abs(integral - 1.0) < 2e-4
            checks["nonnegative_densities"] &= bool(np.min(w) >= -1e-14)
        cache[round(float(x), 12)] = (w1173, w1332, pol)
        if abs(x) < 1e-12:
            checks["isotropic_at_zero_field"] &= bool(np.max(np.abs(w1173 * 4 * math.pi - 1)) < 2e-12)
            checks["isotropic_at_zero_field"] &= bool(np.max(np.abs(w1332 * 4 * math.pi - 1)) < 2e-12)
        if x >= 0:
            p4n, p2n, _ = cascade(float(-x))
            checks["even_gamma_under_field_reversal"] &= all(abs(p4n[m] - p4[-m]) < 1e-12 for m in p4)
            checks["even_gamma_under_field_reversal"] &= all(abs(p2n[m] - p2[-m]) < 1e-12 for m in p2)
            for mu in (-1.0, -0.5, 0.0, 0.5, 1.0):
                checks["even_gamma_under_field_reversal"] &= abs(e2_density(mu, p4n, 4, 2) - e2_density(mu, p4, 4, 2)) < 1e-12
                checks["even_gamma_under_field_reversal"] &= abs(e2_density(mu, p2n, 2, 0) - e2_density(mu, p2, 2, 0)) < 1e-12
        i0 = int(np.argmin(np.abs(mus)))
        for line, w in (("1173", w1173), ("1332", w1332)):
            rows.append({
                "x": float(x), "P5": pol, "line_keV": line,
                "polar_over_equatorial": float(w[-1] / w[i0]),
                "W_polar_times_4pi": float(4 * math.pi * w[-1]),
                "W_equatorial_times_4pi": float(4 * math.pi * w[i0]),
            })

    out_csv = OUT / "ch50-gamma-cascade.csv"
    with out_csv.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader(); writer.writerows(rows)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.6), constrained_layout=True)
    colors = {0.0: "#555555", 1.0: "#c44e52", 2.0: "#4c72b0"}
    for x in (0.0, 1.0, 2.0):
        p4, p2, pol = cascade(x)
        ax1.plot(mus, [4*math.pi*e2_density(float(mu), p4, 4, 2) for mu in mus],
                 color=colors[x], lw=2, label=f"x={x:g}, P={pol:.2f}")
    ax1.axvline(0, color="#777", lw=.8); ax1.axvline(1, color="#777", lw=.5, alpha=.4); ax1.axvline(-1, color="#777", lw=.5, alpha=.4)
    ax1.set(xlabel=r"$\cos\theta$ relative to the source axis", ylabel=r"$4\pi W(\theta)$", title="Both ideal E2 lines overlay")
    ax1.grid(alpha=.22); ax1.legend(fontsize=8)

    ratios=[]
    for x in xs:
        p4,p2,_=cascade(float(x))
        ratios.append(e2_density(1.0,p4,4,2)/e2_density(0.0,p4,4,2))
    ax2.plot(xs, ratios, color="#6b4c9a", lw=2, label="either E2 line")
    ax2.axhline(1,color="#555",lw=.8);ax2.axvline(0,color="#555",lw=.8,linestyle=":")
    ax2.set(xlabel=r"$x$ (effective field / temperature parameter)",ylabel=r"$W(0)/W(\pi/2)$",title="Ideal point-direction ratio")
    ax2.grid(alpha=.22);ax2.legend(fontsize=8)
    fig.suptitle("Illustrative ⁶⁰Co → ⁶⁰Ni gamma cascade (E2-dominant approximation)", fontsize=12)
    for ax in (ax1,ax2): ax.spines[["top","right"]].set_visible(False)
    svg=OUT/"ch50-figure-gamma-cascade.svg"
    png=OUT/"ch50-figure-gamma-cascade.png"
    fig.savefig(svg, metadata={"Title":"Illustrative Co-60 gamma cascade"})
    fig.savefig(png,dpi=180)
    plt.close(fig)

    result={
        "model":"5+ thermal parent; main allowed-GT 5+→4+ branch; traced unobserved rank-one lepton spin; first 4+→2+ E2-dominant line; traced first photon; second 2+→0+ E2 line; ideal point-direction ratio; selected dominant cascade only; no competing 347.14-keV branch, internal conversion, detector acceptance/background, or finite M3 correction",
        "checks":{key: bool(value) for key,value in checks.items()},
        "omitted_physics":["weak 347.14-keV competing gamma branch", "nonzero internal conversion", "0.12% beta branch", "1173-keV M3 admixture", "detector acceptance and background"],
        "x_samples":{str(x):{"P5":cascade(x)[2],"R1173":next(r["polar_over_equatorial"] for r in rows if r["x"]==x and r["line_keV"]=="1173"),"R1332":next(r["polar_over_equatorial"] for r in rows if r["x"]==x and r["line_keV"]=="1332")} for x in (0.0,1.0,2.0)},
        "max_density_normalization_error":float(max(abs(2*math.pi*np.trapezoid(np.array([e2_density(float(mu),cascade(float(x))[0],4,2) for mu in mus]),mus)-1) for x in xs)),
        "files":{},
    }
    for path in (Path(__file__),out_csv,svg,png):
        result["files"][path.name]={"sha256":hashlib.sha256(path.read_bytes()).hexdigest(),"bytes":path.stat().st_size}
    (OUT/"ch50-gamma-cascade-check.json").write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print(json.dumps(result,indent=2,ensure_ascii=True))
    if not all(checks.values()):
        raise SystemExit("one or more gamma-cascade checks failed")


if __name__ == "__main__":
    main()
