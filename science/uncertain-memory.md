# When the memory axes are uncertain

Use the [ordered triple](model.md) with fixed absolute volume d > 0, one noisy use in the first gap and joint storage allowed after the second arrival. The channel is unital. Its Bloch matrix belongs to a known compact set S, but the actual matrix is unavailable to the receiver. The adversary may choose any permitted triple and matrix before the receiver's private randomization. Let T₀ be the point of smallest Frobenius norm in the convex hull of S. The optimal worst-case success probability is

```math
\frac12+\frac d{12}\max\{1,\|T_0\|_F\}.
```

The constraint applies to a single use. Repeated trials on a common unknown device could instead permit calibration.

## Mix to get an upper bound

For any fixed strategy and triple the success probability is linear in the channel since it acts once. A distribution on S realizing T₀ makes the average channel unital with that matrix. Some permitted channel therefore does no better than the average for each triple. The [calibrated bound](affine-memory.md) for T₀ gives the converse, including early filters and classical records. Minimizing the norm of the individual possibilities would miss the effect of calibration uncertainty.

## One measurement works throughout the set

If the norm is at most one use the classical first-gap strategy. Otherwise store the first qubit untouched. In the notation of the [singlet and triplet calculation](converse.md) let H(T) denote the chirality operator after application of the channel to the first system,

```math
H(T)=\sum_i (T e_i)\cdot\sigma\otimes A_i.
```

Each Pauli block squares to a scalar. The column from the singlet to the three triplets consequently has two equal singular values 2‖T‖ in Frobenius matrix notation. Use the sign observable H(T₀)/(2‖T₀‖), guessing fairly on its kernel. Pulling it back through any unital T retains only Pauli terms nontrivial at all three slots, because the adjoint maps traceless operators to traceless operators. Apply a random common proper rotation on arrival to the three inputs as in the [calibrated construction](affine-memory.md). Averaging a tensor of order three leaves only its alternating component. Thus the score is pointwise, independent of the other pair overlaps.

By the [rotational prior](converse.md), the difference of the averaged states after storage is d H(T)/24. Orthogonality of the Pauli tensors gives Tr(H(T₀)H(T)) = 16 Tr(T₀ᵀT). It follows that the success increment is

```math
\frac d{12}\frac{\mathrm{Tr}(T_0^{\mathsf T}T)}{\|T_0\|_F}.
```

Differentiating the squared norm on the segment from T₀ toward T gives numerator at least ‖T₀‖². This proves simultaneous attainment. A displacement of the Bloch center could introduce lower-degree tensors, so this argument specifically requires unital storage.

## An exact angular tolerance

Suppose the memory contracts isotropically by λ in [0,1] and then rotates through at most θ in [0,π] about any axis. For θ ≤ 2π/3 the smallest possible trace is λ(1+2cos θ). Averaging boundary rotations over signed coordinate axes gives a scalar matrix with precisely that trace, minimizing Frobenius norm by Cauchy–Schwarz. For larger caps the same average at 2π/3 gives zero. Hence a strict gain occurs exactly when λ(1+2cos θ) > √3. Every individual unitary rotation has the same calibrated performance, yet the family can collectively remove the advantage.

## Check the example

Run `python3 verification/check_uncertain_memory.py` from the repository root using Python 3.10 or later. The test averages explicit rotation matrices around the signed coordinate axes and checks the worst-axis visibility of the robust observable at two angle budgets. The final line is `OK`. The finite test illustrates the argument. The general guarantee follows from the proof.

[Overview](../README.md) · [Worked example](../learning/README.md#uncertain-memory) · [Code](../verification/check_uncertain_memory.py)
