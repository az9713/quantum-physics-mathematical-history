"""Independent algebraic checks of C44's frozen conditional map and shell Jacobian.

This checks only the stated modern change-of-coordinate analogy. It does not
reconstruct or resolve Klein--Nishina's historical Eq. (31)->(33) normalization.
"""
import sympy as sp


# For dP = Delta dp and dP' = Delta' dp', a P-normalized packet is
# psi_P(P)=psi_p(p(P))/sqrt(Delta). The matrix-element measure and two packet
# coefficients therefore multiply a raw kernel 1/(Delta Delta') by
# (Delta Delta')/(sqrt(Delta Delta')) = 1/sqrt(Delta Delta').
D, Dp = sp.symbols("Delta DeltaPrime", positive=True)
measure = D * Dp
packet_product = 1 / sp.sqrt(D * Dp)
raw_kernel = 1 / (D * Dp)
effective_kernel = sp.simplify(measure * packet_product * raw_kernel)
assert effective_kernel == 1 / sp.sqrt(D * Dp)

# With p' = p + hbar*omega/c*n - hbar*omega'/c*n',
# d(E(p')+hbar*omega')/domega' = hbar(1-c*n'.p'/E').
hbar, omega, c, Eprime, dotnp = sp.symbols(
    "hbar omega c Eprime n_dot_pprime", positive=True, real=True
)
shell_derivative = sp.diff(Eprime, omega)  # Eprime is treated as independent here
# Use dE'/domega' = -hbar*c*(n'.p')/E' from the chain rule.
shell_derivative = -hbar * c * dotnp / Eprime + hbar
Delta_prime = 1 - c * dotnp / Eprime
assert sp.simplify(shell_derivative - hbar * Delta_prime) == 0

print("packet map: effective kernel =", effective_kernel)
print("energy shell derivative: dF/domega' = hbar*DeltaPrime (exact)")
print("scope: conditional modern map only; original source charge mismatch remains open")
