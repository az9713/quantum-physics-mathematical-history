"""Independent numerical spot checks for the bounded C68-S01 review."""
from math import atan, log, pi, sqrt
import numpy as np
from scipy.integrate import quad


def pi00(x):
    return 1.0 - x * atan(1.0 / x)


def pit(x):
    return 0.5 * (x * (1.0 + x * x) * atan(1.0 / x) - x * x)


def angular(omega, g=0.2, nf=2.0):
    a = nf * g * g * omega / (8.0 * pi)
    numeric = quad(lambda q: 2.0 * q * q / (q**3 + a), 0.0, 2.0,
                   epsabs=1e-12, epsrel=1e-12)[0]
    exact = (2.0 / 3.0) * log(1.0 + 8.0 / a)
    return numeric, exact


def main():
    for x in (1e-5, 1e-4, 1e-3):
        print("HDL small-x", x, "Pi00/x-limit", (1-pi00(x))/x,
              "PiT/x", pit(x)/x, "target", pi/4)
    omegas = np.logspace(-9, -2, 120)
    diffs = [abs(angular(w)[0] - angular(w)[1]) for w in omegas]
    print("angular rows", len(omegas), "max abs quadrature error", max(diffs))
    print("prefactor", (2/3) * (2*pi*pi) / (2*pi)**4 * 0.5 * 2,
          "expected g^2 multiplier", 1/(12*pi*pi))
    print("color eigenvalues N=3", -(3+1)/(2*3), (3-1)/(2*3))
    # A constant kernel c on [0,L] has rank-one operator norm cL.
    for L, c in ((10.0, 0.5), (100.0, 2.0)):
        M = np.full((200, 200), c * L / 200)
        print("rank-one discrete norm", L, c, np.linalg.norm(M, 2), "target", c*L)


if __name__ == "__main__":
    main()
