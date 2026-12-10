"""Independent numerical spot checks, not proofs, for ch01 mathematics."""
import math
import json
import ast
import xml.etree.ElementTree as ET
from decimal import Decimal, localcontext
from pathlib import Path


def compositions(total, slots):
    if slots == 1:
        return 1
    return sum(compositions(total - j, slots - 1) for j in range(total + 1))


count_cases = 0
for n in range(1, 6):
    for p in range(8):
        assert compositions(p, n) == math.comb(p + n - 1, p)
        count_cases += 1

for n in range(1, 500):
    integral = n * math.log(n) - n + 1
    remainder = math.lgamma(n + 1) - integral
    assert -1e-11 <= remainder <= math.log(n) + 1e-11

entropy_rows = []
for n in (10, 100, 1000, 10000):
    p = 2 * n
    exact_per_n = (math.lgamma(n + p) - math.lgamma(n) - math.lgamma(p + 1)) / n
    limit = 3 * math.log(3) - 2 * math.log(2)
    bound = (1 + math.log(n + p) + math.log(n) + math.log(p) + math.log((n + p) / n)) / n
    assert abs(exact_per_n - limit) <= bound
    entropy_rows.append((n, exact_per_n, limit - exact_per_n, bound))

for q in (0.001, 0.1, 0.5, 0.9):
    z = math.fsum(q**j for j in range(10000))
    weighted = math.fsum(j * q**j for j in range(10000))
    assert math.isclose(z, 1 / (1 - q), rel_tol=1e-14)
    assert math.isclose(weighted / z, q / (1 - q), rel_tol=1e-14)

# Dimensionless h=k=c=1: check only the frequency/wavelength algebra.
for temperature in (0.1, 1.0, 10.0):
    for wavelength in (0.1, 1.0, 10.0):
        frequency = 1 / wavelength
        frequency_density = 8 * math.pi * frequency**3 / math.expm1(frequency / temperature)
        transformed = frequency_density / wavelength**2
        wavelength_density = 8 * math.pi / (wavelength**5 * math.expm1(1 / (wavelength * temperature)))
        # Algebraically equal exponent arguments may round differently near x=100.
        assert math.isclose(transformed, wavelength_density, rel_tol=1e-13)

print(f"Counted {count_cases} finite composition cases; factorial integral bounds checked n=1..499.")
print("Entropy at P/N=2, units k=1: N, exact s_N, limit-minus-exact, proven bound")
for row in entropy_rows:
    print(" ".join(f"{v:.12g}" for v in row))
print("Canonical sums: 4 q values passed. Frequency/wavelength algebra: 9 cases passed.")

# Independently check the actual saved chapter outputs; do not rerun or mutate its generator.
book_root = Path(__file__).resolve().parents[1]
result_file = book_root / "code/ch01-results.json"
if result_file.exists():
    results = json.loads(result_file.read_text(encoding="utf-8"))
    with localcontext() as ctx:
        ctx.prec = 50
        entropy_max_error = Decimal(0)
        for row in results["finite_entropy"]:
            n, p = row["N"], row["P"]
            independent = Decimal(math.comb(n + p - 1, p)).ln() / n
            error = abs(independent - Decimal(str(row["S_over_Nk"])))
            entropy_max_error = max(entropy_max_error, error)
            assert error < Decimal("1e-12")
        observed = Decimal("64.5")
        for name, prediction in (("Planck", "63.8"), ("Wien", "96"), ("Lummer-Jahnke", "65.5")):
            residual = 100 * (Decimal(prediction) - observed) / observed
            recorded = results["RK_table_II_500C"]["comparisons"][name]["relative_residual_percent"]
            assert abs(residual - Decimal(str(recorded))) < Decimal("1e-12")
        for row in results["dimensionless_samples"]:
            x = Decimal(str(row["x"]))
            ex = x.exp()
            ratio = x / (ex - 1)
            rj_error = 100 * ((ex - 1) / x - 1)
            wien_error = -100 / ex
            for key, value in (("U_over_kT", ratio), ("RJ_relative_error_percent", rj_error), ("Wien_relative_error_percent", wien_error)):
                assert math.isclose(float(value), row[key], rel_tol=1e-13, abs_tol=1e-13)
    tree = ET.parse(book_root / "figures/ch01-complexions.svg")
    svg_ns = "{http://www.w3.org/2000/svg}"
    children = list(tree.getroot())
    triples = []
    for index, child in enumerate(children):
        if child.tag != svg_ns + "text":
            continue
        triple = ast.literal_eval(child.text)
        triples.append(triple)
        symbols = children[index + 1:index + 7]
        decoded = [0]
        for symbol in symbols:
            if symbol.tag == svg_ns + "circle":
                decoded[-1] += 1
            else:
                assert symbol.tag == svg_ns + "line"
                decoded.append(0)
        assert tuple(decoded) == triple
    expected = {(a, b, 4 - a - b) for a in range(5) for b in range(5 - a)}
    assert len(triples) == 15 and set(triples) == expected
    print(f"Actual saved outputs: all 4 finite entropy rows checked using exact integer binomials and 50-digit logarithms; maximum discrepancy {float(entropy_max_error):.3g}.")
    print("Actual saved outputs: 3 historical residuals and 12 dimensionless numbers independently checked with 50-digit Decimal arithmetic.")
    print("Actual SVG: all 15 labels independently decoded from the following six dot/bar elements; all correct and exhaustive.")
