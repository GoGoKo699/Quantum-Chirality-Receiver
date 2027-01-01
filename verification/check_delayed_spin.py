"""Compare physical chirality triples with the common tilted-filter witness."""
from itertools import permutations, product
from math import sqrt

import numpy as np

I = np.eye(2)
X = np.array([[0, 1], [1, 0]])
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1, -1])
PAULI = [X, Y, Z]


def close(a, b):
    np.testing.assert_allclose(a, b, rtol=1e-12, atol=1e-12)


def triples(sign):
    """The 24 ordered orthonormal frames of the requested handedness."""
    for perm in permutations(range(3)):
        parity = round(np.linalg.det(np.eye(3)[list(perm)]))
        for s in product((1, -1), repeat=3):
            if parity * s[0] * s[1] * s[2] == sign:
                yield [(I + h * PAULI[i]) / 2 for i, h in zip(perm, s)]


def transmit(etas, tilt, triple):
    """Keep both outcomes and correct the later inputs on the second."""
    first, second, third = triple
    p = np.diag(np.sqrt([(1 + tilt) / 2, (1 - tilt) / 2]))
    total = np.zeros((8, 8), complex)
    for correction in (I, X):
        k = p @ correction
        state = k @ first @ k.conj().T
        memory = sum(e @ state @ e.conj().T for e in etas)
        total += np.kron(memory, np.kron(correction @ second @ correction,
                                        correction @ third @ correction))
    close(total.trace(), 1)
    return total


def joint(eta, t):
    kraus = (np.diag([1, sqrt(eta)]), np.array([[0, sqrt(1 - eta)], [0, 0]]))
    out = {s: [transmit(kraus, t, r) for r in triples(s)] for s in (1, -1)}
    assert len(out[1]) == len(out[-1]) == 24
    diff = np.mean(out[1], axis=0) - np.mean(out[-1], axis=0)
    vals, basis = np.linalg.eigh(diff)
    operator = (basis * np.where(abs(vals) > 1e-12, np.sign(vals), 0)) @ basis.conj().T
    score = 0.5 + abs(vals).sum() / 4
    for s, states in out.items():
        # Average the physical orientations, separately for each sign.
        correct = [(1 + s * np.trace(operator @ state)) / 2 for state in states]
        close(np.mean(correct), score)
    return score


def main():
    close(joint(0, 1), 7 / 12)
    close(joint(1, 0), 0.5 + sqrt(3) / 12)
    separated = joint(1 / 4, 3 / 4)
    close(separated, 0.5 + (sqrt(681) + sqrt(57)) / 384)
    assert separated > 7 / 12
    for eta, t in ((1 / 4, 3 / 4), (2 / 5, 6 / 11), (1 / 3, 0.95)):
        k2 = eta * (1 - t * t)
        b = eta + (1 - eta) * t
        f = 2 * k2 + b * b
        g = 12 * (joint(eta, t) - 0.5)
        assert g > sqrt(f)
        close(g**4 - (f + t * t) * g**2 + t * t * b * b, 0)
        close(1 - f - t * t + t * t * b * b, (1 - t * t) * (1 - b * b - 2 * eta))
        if eta == 1 / 4:
            close(sqrt(f), 15 / 16)
            assert sqrt(f) < 1 < g
        if eta == 2 / 5:
            close(f, 12 / 11)
            assert 2 * eta + eta**2 < 1 < f
    print(f"Survival 1/4 with both branches: joint {separated:.9f}, classical {7/12:.9f}")
    print("48 ordered frames, two endpoint tests and three interior filters passed")


if __name__ == "__main__":
    main()
