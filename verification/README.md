# Reproduce the matrix checks

From the repository root, install NumPy in a Python 3 environment and run the verifier.

```sh
python -m pip install -r verification/requirements.txt
python verification/verify.py
python verification/verify_affine.py
python verification/verify_flagged_polarization.py
python verification/verify_channel_outputs.py
```

The fixed-seed script checks these identities in matrices of size 2, 4, and 8.

- The first three tensor moments of the 24 proper signed-axis rotations with integer arithmetic. These reproduce the Haar twirl for product triples of Bloch vectors. The matrix checks also establish the chirality polynomial $`\chi^3=12\chi`$ and traces $`\mathrm{tr}\chi=0`$ and $`\mathrm{tr}\chi^2=48`$.
- The classical Pauli receiver and the conditional trace norm for sample first-slot effects. The equal-fidelity example independently checks that two idealized channels at average fidelity $`3/4`$ fall on opposite sides of the threshold.
- The unital converse with 1,944 Kraus branches, including the endpoints and random partial measurements, across 648 channel spectra in rotated frames. The spectral samples come from fixed boundary cases and a reproducible set of Pauli-channel mixtures.
- Both parity choices of the Bell measurement, its rank-one projectors, and the weighted final-spin measurement. The cyclic pullback is checked for each of the 647 nonzero channel spectra.
- The staged amplitude-damping lower bound by direct pullback of the branch-conditioned readout and explicit common input rotations.

The [scientific account](../science/README.md) gives the analytic arguments for the full parameter ranges. The finite floating-point checks use a tolerance of $`10^{-11}`$.

## Amplitude damping

The first verifier checks the tilted-filter trace-norm formula and the damping-axis maximization on a fixed grid. It compares the two nonzero positive and negative eigenvalues with direct diagonalization and checks the determinant in the staged saturation criterion, including equatorial and axial last-slot directions. It also reconstructs the pullback of the aligned joint receiver and checks the worked survival example. The [frontier proof](../science/amplitude-damping-frontier.md) establishes the strict second-gap separation for every interior survival probability.

## Flagged polarization loss

The [polarization verifier](verify_flagged_polarization.py) checks the decoded logical identity, state-independent erasure flags, two-survivor spin effects, the staged measurement, and the comparison with a mask-only decoder. The exact ranges and optimality arguments are in the [flagged-memory theorem](../science/flagged-polarization-memory.md).

## Affine qubit storage

The [affine verifier](verify_affine.py) diagonalizes eight-dimensional operators built directly from the channels and filters. It checks both branches separately for swap parity, pair leakage and chirality response on 64 fixed-seed physical channels and singular cases. The [matched contractions](../science/affine-memory.md#same-contraction-opposite-decisions) give statistics 1.0589 and 0.8829 with witness coefficients 1.00711484 and 0.99175317. The second coefficient describes that one filter. The optimal coefficient there is one, by the theorem. Numerical tolerances apply to matrix identities only.

## Three channel outputs

The [channel verifier](verify_channel_outputs.py) integrates the two physical output ensembles directly. Its Euler-angle quadrature uses eight azimuths for each outer rotation and four Gauss–Legendre nodes for the cosine of the middle angle. Entries have degree at most six in rotation elements. The azimuth sums select zero Fourier modes. The remaining even powers of the middle sine reduce to a polynomial of degree at most six in the cosine.

The checks compare two channel scales, test the chirality moments, reproduce both endpoint scores and sample partial first measurements. The [channel comparison](../science/channel-outputs.md) links to the optimization proof. Sampling alone gives no upper bound.

## When the memory axes are uncertain

[Proof](../science/uncertain-memory.md)

Run `python3 verification/check_uncertain_memory.py` from the repository root using Python 3.10 or later. The test averages explicit rotation matrices around the signed coordinate axes and checks the worst-axis visibility of the robust observable at two angle budgets. The final line is `OK`. The finite test illustrates the argument. The general guarantee follows from the proof.

## Late information

Run `python verification/check_delayed_spin.py` from the repository root. The script constructs 24 physical orthonormal frames for each handedness, keeps both filter outcomes, applies the damping Kraus operators and diagonalizes the difference of averaged output states. It checks the success for each sign after averaging the rotations. It also tests that using only the Bell coefficient would miss a joint gain at survival 1/4.

```text
Survival 1/4 with both branches: joint 0.587619300, classical 0.583333333
48 ordered frames, two endpoint tests and three interior filters passed
```

The test covers finite instances with volume magnitude one. The [comparison](../science/delayed-spin.md) uses the general proofs for other orientations, the delayed spin bound and the exact joint threshold.
