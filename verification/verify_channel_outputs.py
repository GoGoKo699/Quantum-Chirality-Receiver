"""Check channel hypotheses by integrating the physical outputs in Euler angles."""

import numpy as np

from verify import I, PAULI, chirality, filtered_branch, trace_norm


def check(actual, expected):
    np.testing.assert_allclose(actual, expected, rtol=0, atol=1e-11)


def frames():
    """Integrate the rotation polynomials through degree six used here."""
    def about_z(angle):
        c, s = np.cos(angle), np.sin(angle)
        return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])

    circle = [about_z(k * np.pi / 4) for k in range(8)]
    for c, weight in zip(*np.polynomial.legendre.leggauss(4)):
        s = np.sqrt(1 - c*c)
        middle = np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
        for left in circle:
            for right in circle:
                yield weight / 128, left @ middle @ right


WEIGHTS, ROTATIONS = map(np.array, zip(*frames()))
LINEAR = np.array([[0, 1, 0], [1, 0, -1], [0, 1, 0]])
RMR = ROTATIONS @ LINEAR @ ROTATIONS.transpose(0, 2, 1)
RV = ROTATIONS[:, :, 1]


def difference(probes, t):
    """Return the averaged state difference divided by t cubed."""
    images = probes @ RMR.transpose(0, 2, 1)

    def outputs(sign):
        bloch = t * (images + sign * RV[:, None])
        states = (I + np.einsum("rsi,iab->rsab", bloch, PAULI)) / 2
        return np.einsum("rab,rcd,ref->racebdf", *states.transpose(1, 0, 2, 3))

    diff = (outputs(1) - outputs(-1)).reshape(-1, 8, 8)
    return np.einsum("r,rij->ij", WEIGHTS, diff) / t**3


def probes(r):
    azimuth = 2 * np.pi * np.arange(3) / 3
    return np.column_stack((np.sqrt(r) * np.cos(azimuth),
                            np.sqrt(r) * np.sin(azimuth),
                            np.full(3, np.sqrt(1-r))))


def pair_marginal(matrix):
    return np.trace(matrix.reshape(2, 4, 2, 4), axis1=0, axis2=2)


def readout(diff, axis, q, visibility):
    """Keep both filter outcomes and apply the depolarizing memory directly."""
    score = 0.0
    for sign in (1, -1):
        k = np.kron(filtered_branch(sign*q, axis) / np.sqrt(2), np.eye(4))
        branch = k @ diff @ k
        erased = np.kron(I / 2, pair_marginal(branch))
        score += trace_norm(visibility*branch + (1-visibility)*erased) / 4
    return score


def main():
    chi = chirality()
    trial = np.array([[1., 0, 0], [0, 1., 0], [0, .6, .8]])
    for triple in (trial, probes(.5), np.eye(3)):
        diff = difference(triple, .1)
        check(diff, difference(triple, .05))
        check(pair_marginal(diff), 0)
        check(np.trace(diff @ chi), 0)
        check(np.trace(diff @ chi @ chi), 0)
        if trace_norm(diff) < .1:
            raise AssertionError("The selected probes should carry a signal.")

    x, y, z = probes(.5)
    axis = (y-z) / np.linalg.norm(y-z)
    classical = readout(difference(np.array([x, y, z]), .1), axis, 1, 0)
    check(classical, 9/40)

    roots = np.roots([816, -1704, 1163, -259])
    r, = [u.real for u in roots if abs(u.imag) < 1e-12 and .5 < u.real < 37/68]
    diff = difference(probes(r), .1)
    full = (4*np.sqrt(r*(1-r)) + np.sqrt(37*r-34*r*r)) / 20
    check(trace_norm(diff) / 4, full)
    crossing = classical / full
    check(crossing, .87069856778124)
    check(readout(diff, axis, 0, crossing), classical)
    for visibility in (.75, .9):
        check(readout(diff, axis, 0, visibility), visibility * full)
        for q in (.3, .7):
            if readout(diff, axis, q, visibility) > max(classical, visibility*full) + 1e-11:
                raise AssertionError("A sampled branch pair exceeded the predicted optimum.")
    print(f"Channel outputs passed. Classical {classical:.9f}, ideal {full:.9f}, "
          f"crossing {crossing:.9f}.")


if __name__ == "__main__":
    main()
