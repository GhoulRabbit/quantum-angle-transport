"""Numerical checks of the constructive plan. Requires NumPy."""
import math
import numpy as np


def root(a):
    values, vectors = np.linalg.eigh(a)
    return (vectors * np.sqrt(np.maximum(values, 0))) @ vectors.conj().T


def zero_basis(a, b):
    """Hollowize two traceless Hermitians by interpolating Fourier phases."""
    n = len(a)
    if n == 1:
        return np.eye(1, dtype=complex)
    _, u = np.linalg.eigh(a)
    j = np.arange(n)

    def col(k):
        return u @ np.exp(2j * np.pi * k * j / n) / math.sqrt(n)

    def expectation(k):
        x = col(k)
        return np.vdot(x, b @ x).real

    values = [expectation(k) for k in range(n)]
    lo, hi = float(np.argmin(values)), float(np.argmax(values))
    if max(values) - min(values) > 1e-12:
        for _ in range(60):
            mid = (lo + hi) / 2
            if expectation(mid) > 0:
                hi = mid
            else:
                lo = mid
    x = col((lo + hi) / 2)
    complement = np.linalg.svd(x.conj()[None, :], full_matrices=True)[2][1:].conj().T
    rest = zero_basis(complement.conj().T @ a @ complement,
                      complement.conj().T @ b @ complement)
    return np.column_stack([x, complement @ rest])


def density(rng, d, r):
    z = rng.normal(size=(d, r)) + 1j * rng.normal(size=(d, r))
    a = z @ z.conj().T
    return a / np.trace(a)


def check():
    rng = np.random.default_rng(20261206)
    errors = []
    for d in range(2, 9):
        for r, s in [(1, d), (d, 1), (d, d), (d - 1, d - 1), (2, 2)]:
            rho, sigma = density(rng, d, r), density(rng, d, s)
            a, b0 = root(rho), root(sigma)
            u, singular, vh = np.linalg.svd(a.conj().T @ b0)
            f = sum(singular)
            b = b0 @ (u @ vh).conj().T
            k = zero_basis(a.conj().T @ a - b.conj().T @ b,
                           a.conj().T @ b - f * (a.conj().T @ a))
            x, y = a @ k, b @ k
            weights = np.sum(abs(x) ** 2, axis=0)
            errors.append(max(np.linalg.norm(x @ x.conj().T - rho),
                              np.linalg.norm(y @ y.conj().T - sigma),
                              max(abs(weights - np.sum(abs(y) ** 2, axis=0))),
                              max(abs(np.sum(x.conj() * y, axis=0) - f * weights))))
    assert max(errors) < 1e-10
    for p in [1, 1.25, 1.5, 1.75, 1.9, 1.99]:
        t = 0.5 * 2 ** (-2 * p / (2 - p))
        # Rationalization avoids subtracting two nearly equal chord lengths.
        angle_saving = math.asin(math.sqrt(t))
        chord_saving = math.sqrt(2 * t) / (1 + math.sqrt(1 - math.sqrt(t)))
        assert math.pi / 2 * t ** (1 / p) < angle_saving
        assert math.sqrt(2) * t ** (1 / p) < chord_saving
    print(f"{len(errors)} marginal pairs; maximum absolute residual {max(errors):.3g}")
    print("Six subquadratic orders checked for both qubit witnesses.")


if __name__ == "__main__":
    check()
