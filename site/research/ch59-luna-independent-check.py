"""Independent finite-matrix checks for C59 (not a substitute for derivations)."""
import numpy as np


def generators():
    z = np.zeros((3, 3), dtype=complex)
    mats = []
    # Standard Gell-Mann matrices divided by two: tr(Ta Tb)=delta_ab/2.
    m = z.copy(); m[0, 1] = m[1, 0] = 1; mats.append(m / 2)
    m = z.copy(); m[0, 1] = -1j; m[1, 0] = 1j; mats.append(m / 2)
    m = z.copy(); m[0, 0] = 1; m[1, 1] = -1; mats.append(m / 2)
    m = z.copy(); m[0, 2] = m[2, 0] = 1; mats.append(m / 2)
    m = z.copy(); m[0, 2] = -1j; m[2, 0] = 1j; mats.append(m / 2)
    m = z.copy(); m[1, 2] = m[2, 1] = 1; mats.append(m / 2)
    m = z.copy(); m[1, 2] = -1j; m[2, 1] = 1j; mats.append(m / 2)
    m = z.copy(); m[0, 0] = m[1, 1] = 1; m[2, 2] = -2; mats.append(m / (2 * np.sqrt(3)))
    return mats


def color_checks():
    t = generators()
    assert max(abs(np.trace(a @ b) - (0.5 if i == j else 0))
               for i, a in enumerate(t) for j, b in enumerate(t)) < 1e-14
    comp_err = 0.0
    for i in range(3):
        for j in range(3):
            for k in range(3):
                for l in range(3):
                    lhs = sum(a[i, j] * a[k, l] for a in t)
                    rhs = 0.5 * ((i == l and j == k) - (i == j and k == l) / 3)
                    comp_err = max(comp_err, abs(lhs - rhs))
    casimir = sum(a @ a for a in t)
    casimir_err = np.max(np.abs(casimir - 4 * np.eye(3) / 3))
    assert comp_err < 1e-14 and casimir_err < 1e-14

    rng = np.random.default_rng(591)
    z = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3))
    q, _ = np.linalg.qr(z)
    q[:, 0] *= np.linalg.det(q.conj().T)  # set determinant to one
    assert abs(np.linalg.det(q) - 1) < 1e-13
    eps = np.zeros((3, 3, 3), dtype=int)
    for perm, val in [((0, 1, 2), 1), ((1, 2, 0), 1), ((2, 0, 1), 1),
                      ((0, 2, 1), -1), ((2, 1, 0), -1), ((1, 0, 2), -1)]:
        eps[perm] = val
    transformed = np.einsum('ia,jb,kc,abc->ijk', q, q, q, eps)
    singlet_err = np.max(np.abs(transformed - eps))
    assert singlet_err < 1e-12
    return comp_err, casimir_err, singlet_err


def minkowski_dot(a, b):
    return a[0] * b[0] - np.dot(a[1:], b[1:])


def annihilation_checks():
    # Evaluate the contracted trace result from explicit massless CM momenta.
    # pminus points +z, pplus -z, final fermion is at polar angle theta.
    s = 25.0
    e = np.sqrt(s) / 2
    max_err = 0.0
    for c in np.linspace(-1, 1, 101):
        st = np.sqrt(max(0.0, 1 - c * c))
        pm = np.array([e, 0.0, 0.0, e])
        pp = np.array([e, 0.0, 0.0, -e])
        k = np.array([e, e * st, 0.0, e * c])
        kp = np.array([e, -e * st, 0.0, -e * c])
        contraction = 8 * (minkowski_dot(pm, k) * minkowski_dot(pp, kp)
                           + minkowski_dot(pm, kp) * minkowski_dot(pp, k))
        target = s * s * (1 + c * c)
        max_err = max(max_err, abs(contraction - target))
    assert max_err < 1e-12
    # Integral over solid angle and flux/phase-space normalization.
    integral = 2 * np.pi * (2 + 2 / 3)
    assert abs(integral - 16 * np.pi / 3) < 1e-14
    return max_err, integral


if __name__ == '__main__':
    ce, ke, se = color_checks()
    ae, integral = annihilation_checks()
    print(f'color completeness max error: {ce:.3e}')
    print(f'fundamental Casimir max error: {ke:.3e}')
    print(f'random SU(3) epsilon-singlet max error: {se:.3e}')
    print(f'e+e- trace contraction max error: {ae:.3e}')
    print(f'angular integral: {integral:.15g}')
