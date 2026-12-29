"""Cross-check joint handedness decisions using direct channels and Helstrom signs."""
import numpy as np

from verify import (I, PAULI, TOL, adjoint_channel, branch_chirality, chirality,
                    filtered_branch, kron, pull_back_first, spin)


def choi(T, c):
    return (kron(I + spin(c), I)
            + sum(kron(spin(T[:, i]), p.T) for i, p in enumerate(PAULI))) / 4


def test_statistic(T, c):
    return np.sum(T**2) + c @ c + 2 * np.linalg.norm(T.T @ c)


def coefficient(T, c, t, n):
    transverse = (1 - t*t) * (np.sum(T**2) - np.linalg.norm(T @ n)**2)
    root = np.linalg.norm(T @ n + t*c)
    return (np.hypot(np.sqrt(max(transverse, 0)), t + root)
            + np.hypot(np.sqrt(max(transverse, 0)), t - root)) / 2


def verify(T, c, t, n):
    assert np.linalg.eigvalsh(choi(T, c))[0] > -TOL
    F = filtered_branch(t, n)
    H = branch_chirality(F, T, c)
    eig, vec = np.linalg.eigh(H)
    decision = (vec * np.where(abs(eig) < TOL, 0, np.sign(eig))) @ vec.conj().T
    g = coefficient(T, c, t, n)
    np.testing.assert_allclose(sum(abs(eig))/8, g, atol=TOL, rtol=0)
    U = np.cross(n, np.eye(3)[np.argmin(abs(n))])
    U = spin(U/np.linalg.norm(U))
    first, second = F/np.sqrt(2), F @ U/np.sqrt(2)
    effects = [a.conj().T @ a for a in (first, second)]
    np.testing.assert_allclose(sum(effects), I, atol=TOL, rtol=0)
    # Scalar coefficients surviving a common rotation. Check each branch
    # before summation to exclude accidental cancellations between outcomes.
    rotate = kron(I, U, U)
    chi = chirality()
    L = sum(kron(p, p, I) - kron(p, I, p) for p in PAULI)
    swap = kron(I, np.eye(4)[[0, 2, 1, 3]])
    for K, op in ((first, decision), (second, rotate @ decision @ rotate)):
        pulled = pull_back_first(op, lambda z: K.conj().T @ adjoint_channel(z, T, c) @ K)
        np.testing.assert_allclose(pulled + swap @ pulled @ swap, 0, atol=TOL, rtol=0)
        np.testing.assert_allclose(np.trace(pulled @ L), 0, atol=TOL, rtol=0)
        np.testing.assert_allclose(np.trace(pulled @ chi), 4*g, atol=TOL, rtol=0)
    if t < 1:
        gain = np.sum(T**2) + 2*t * ((T @ n) @ c) + t*t * (c @ c)
        if abs(gain - 1) > 1e-7:
            assert (g > 1) == (gain > 1)
    return g


def random_channel(rng):
    # A random isometry into a qubit and a four-level environment.
    Q, _ = np.linalg.qr(rng.normal(size=(8, 2)) + 1j*rng.normal(size=(8, 2)))
    def vector(x):
        y = sum(K @ x @ K.conj().T for K in Q.reshape(4, 2, 2))
        return np.array([np.trace(y @ p).real/2 for p in PAULI])
    return np.column_stack([vector(p) for p in PAULI]), vector(I)


def main():
    T = np.diag([.70, .35, .30])
    for axis, value in ((0, 1.0589), (2, .8829)):
        n = np.eye(3)[axis]
        c = .22*n
        np.testing.assert_allclose(test_statistic(T, c), value, atol=TOL, rtol=0)
        g = verify(T, c, .95, n)
        assert (g > 1) == (axis == 0)
        print(f"axis {axis+1}: statistic {value:.4f}, g(0.95) = {g:.8f}")
    rng = np.random.default_rng(347)
    for _ in range(64):
        T, c = random_channel(rng)
        n = rng.normal(size=3)
        n /= np.linalg.norm(n)
        for t in (0, rng.uniform(.01, .99), 1):
            verify(T, c, t, n)
    for T, c in ((np.eye(3), np.zeros(3)), (np.zeros((3, 3)), np.array([0., 0., 1.])),
                 (np.diag([0., 0., 1.]), np.zeros(3))):
        for t in (0, .4, 1):
            verify(T, c, t, np.array([0., 0., 1.]))
    print("Affine channel, Helstrom sign, pair cancellation and boundary checks passed.")


if __name__ == "__main__":
    main()
