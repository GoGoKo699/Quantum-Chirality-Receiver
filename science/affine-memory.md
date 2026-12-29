# A test for every calibrated qubit memory

A memory may move the center of the Bloch ball as well as contract it. That displacement can help a receiver who extracts some information before storing the first qubit. Even its **direction** matters. Two memories below have the same contractions and displacement length. Only one improves on a classical record.

## Decision and score

Use the [ordered triple and score](model.md) at volume magnitude $`d\gt 0`$. The first gap permits classical records plus one use of the known qubit channel

```math
\mathcal N(\rho(r))=\rho(Tr+c).
```

The joint receiver may keep the memory output and the second qubit until the third arrives. The channel environment is inaccessible. All decisions count, including branches with no residual information.

**Theorem.** Set $`F=\lVert T\rVert_F^2`$. The joint minimax success strictly exceeds the [classical first-gap optimum](converse.md#a-classical-first-gap) of $`1/2+d/12`$ exactly when

```math
F+\lVert c\rVert^2+2\lVert T^{\mathsf T}c\rVert\gt 1.
```

For the score itself, optimize over a strength $`0\le t\le 1`$ and a unit vector $`n`$ in the memory input frame. Define

```math
\begin{aligned}
p&=\lVert Tn+tc\rVert^2,\\
R&=(1-t^2)(F-\lVert Tn\rVert^2),\\
g(t,n)&=\tfrac12\bigl(\sqrt{R+(t+\sqrt p)^2}
                       +\sqrt{R+(t-\sqrt p)^2}\bigr).
\end{aligned}
```

Then

```math
P_{\mathrm{joint}}^\star=\tfrac12+\tfrac{d}{12}\max_{t,n}g(t,n).
```

The maximum exists by compactness. The receiver below works pointwise in the triple, so a lower-bound promise on the volume has the same formula with the least allowed magnitude. For a general affine channel the optimum with a **classical second gap** remains a separate question.

## Why one filter suffices

Use the [rotational prior, singlet and triplet identity, and polar decomposition](converse.md). Before applying the channel, all those steps hold for any first-slot instrument. After refinement to one Kraus operator per outcome, the weights $`s=\mathrm{Tr}(K^\dagger K)/2`$ sum to one. Dropping the right unitary for the norm calculation leaves the positive filter $`\sqrt{s(I+t\,n\cdot\sigma)}`$. Define

```math
M=\sqrt{1-t^2}\,I_3+(1-\sqrt{1-t^2})nn^{\mathsf T}.
```

The channel sends the identity to $`I+c\cdot\sigma`$. It sends a traceless Pauli vector with coefficients $`u`$ to one with coefficients $`Tu`$. Thus, after removing the common weight, the images of the three input Pauli matrices are

```math
B_i=t n_i I+(TM e_i+t n_i c)\cdot\sigma.
```

Write $`H=\sum_i B_i\otimes A_i`$ with the [singlet–triplet matrices](converse.md#the-singlet-and-triplet-blocks) on the last two qubits. In the direction $`n`$ the vector part of the filter output is $`Tn+tc`$. Its squared lengths in the two transverse directions sum to $`R`$. Squaring the blocks gives

```math
G=\sum_i B_i^2=(R+p+t^2)I+2t(Tn+tc)\cdot\sigma.
```

The stack identity now yields $`\lVert H\rVert_1=4\mathrm{Tr}\sqrt G=8g(t,n)`$. The averaged input difference is $`d\chi/24`$. The Helstrom score for the refined record is therefore one half plus $`d/12`$ times the weighted average of the branch coefficients. This proves the upper bound with arbitrary classical records, including continuous ones by integration.

To repeat a maximizing branch, choose a half-turn $`U`$ about any axis perpendicular to $`n`$. Use the two Kraus operators

```math
P=\sqrt{(I+t\,n\cdot\sigma)/2},\qquad PU.
```

Their effects add to identity since the half-turn reverses $`n`$. In the second branch apply the same $`U`$ to both later specimens before readout. This applies a common proper rotation before the positive filter in that branch. It leaves the rotational prior and the timing intact. In both branches measure $`\mathrm{sign}(H)`$ jointly, choosing either answer with equal probability on its kernel. No branch is discarded.

## Removing a possible bias

An optimal average over mirror triples need not give the optimal worst-case score. The pair overlaps could shift the two success probabilities in opposite directions. We show that this shift vanishes even when the channel has no convenient real representation.

Apply one random common proper rotation to the inputs as they arrive, before the preceding protocol. The 24 proper signed-axis rotations suffice. Independent even flips of axis signs force a surviving tensor of rank two to use the same axis twice, and one of rank three to use each axis once. Permuting the axes with the compensating signs leaves only the isotropic dot product and the alternating tensor at these ranks. Thus the average uses exactly the first three Haar moments.

For a single branch use the normalized map $`\mathcal F`$ with $`\mathcal F(\sigma_i)=B_i`$, obtained by filtering with $`\sqrt{I+t\,n\cdot\sigma}`$ and applying the channel. The pulled-back sign observable is odd under exchange of the last two specimens, since $`H`$ is. Among rotation-invariant Pauli tensors, only $`\chi`$ and the following pair difference have this parity.

```math
L=\sum_i \sigma_i\otimes(\sigma_i\otimes I-I\otimes\sigma_i).
```

Indeed identity and the pair overlap of specimens two and three are even. The other two pair overlaps exchange places. The only invariant three-body tensor is alternating.

Set $`D=G^{-1/2}`$ on the support of $`G`$ and zero elsewhere. In the singlet-to-triplet column of $`\mathrm{sign}(H)`$ the blocks are $`B_iD`$, by polar decomposition of the stack. With the [triplet phase convention](converse.md#the-singlet-and-triplet-blocks) the column of $`(\mathcal F\otimes\mathrm{id})(L)`$ has blocks $`2\mathrm i B_i`$. Their Hilbert–Schmidt overlap, including the adjoint column, is

```math
2\,\mathrm{Re}\sum_i 2\mathrm i\,\mathrm{Tr}(D B_i^2)=0.
```

Each trace is real because both factors are Hermitian. The fair kernel convention ensures this argument also covers rank-deficient stacks.

The overlap with $`\chi`$ is $`\mathrm{Tr}(\mathrm{sign}(H)H)=8g`$. Since $`\mathrm{Tr}(\chi^2)=48`$, the averaged normalized branch observable is $`g\chi/6`$. The common rotation in the second branch leaves both invariant tensors fixed. Restoring the two weights of one half gives the same observable on the input triple. Its expectation is $`gV/6`$ at signed volume $`V`$, proving the claimed pointwise score.

## The strict boundary

Both $`Tn+c`$ and $`Tn-c`$ are in the unit ball, by testing the physical channel on opposite inputs and reversing one output vector. Convexity gives $`p\le 1`$. At $`t=1`$ the coefficient is exactly one.

For $`t\lt 1`$, $`g^2`$ is the larger root of

```math
z^2-(R+p+t^2)z+t^2p=0.
```

The product of the two nonnegative roots is strictly below one. The larger root exceeds one exactly when the polynomial is negative at one, that is, $`R\gt(1-t^2)(1-p)`$. Dividing by the positive factor gives

```math
F+2t\,n^{\mathsf T}T^{\mathsf T}c+t^2\lVert c\rVert^2\gt1.
```

Choose $`n`$ along $`T^{\mathsf T}c`$ when that vector is nonzero. The supremum of this left-hand side is its limit as $`t`$ tends to one. A strict gain at some interior strength exists precisely when this limit exceeds one. Equality never suffices. The direction maximizing the boundary test need not maximize the score away from the boundary.

## Same contraction, opposite decisions

Take $`T=\mathrm{diag}(0.70,0.35,0.30)`$. Displace the ellipsoid by $`0.22`$ along one principal axis.

| Drift | Threshold statistic | Joint readout |
|---|---:|---|
| Along the first axis | 1.0589 | Strict gain |
| Along the third axis | 0.8829 | Classical optimum |

Both examples are physical. Rotate the drift axis to the third coordinate by a cyclic permutation. Write the transverse contractions as $`a,b`$ and the axial one as $`h`$. The normalized Choi matrix splits into two blocks. After multiplication by four their diagonals are $`1\pm h+0.22`$ and $`1\pm h-0.22`$, with off-diagonal entries $`a\pm b`$ using the matching sign. Both diagonals are positive. The two scaled determinants are 2.4191 and 0.0391 for first-axis drift, 0.5391 and 0.3191 for third-axis drift.

For first-axis drift, $`t=0.95`$ and $`n=e_x`$ give $`g\approx1.00711`$. This explicit witness already beats the benchmark. The example isolates the effect of direction even at identical average fidelity, unitarity and drift length.

For $`c=0`$ the test recovers the [unital threshold](model.md#exact-result-for-unital-memory). For amplitude damping with survival $`\eta`$ the statistic is $`1+2\eta(1-\eta)+2\eta^2`$, equivalently $`1+2\eta`$. The [damping proof](amplitude-damping-frontier.md) additionally identifies the maximizing axis and decides when a classical second gap loses. See the [matrix checks](../verification/README.md) for independent tests of the cancellation and examples.
