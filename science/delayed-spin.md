# A late classical question and two late quantum inputs

An unflagged amplitude-damping channel can be useless for reading a spin axis announced late and useful for deciding the handedness of three arriving qubits. **Every survival probability from just above zero through 1/3 separates these two tests.** The memory channel is identical in the two experiments. The information arriving after storage differs.

## What is held fixed

The receiver keeps unlimited classical data and sends at most one qubit through one calibrated channel. No quantum bypass or environment record is available. In the memory frame the Bloch coordinates (x, y, z) become (√η x, √η y, ηz + 1−η). The excitation survival η ranges from zero to one.

| Experiment | After storage | Classical benchmark | Strict gain |
|---|---|---|---|
| [Delayed spin](https://github.com/GoGoKo699/Delayed-Spin-Memory/blob/5d80a992eb5a9a5269942aa6cc875efb2a1fc3a0/science/damping.md) | Learn one uniformly chosen axis among m ≥ 4 irreducible anticommuting axes. Guess the fair sign encoded in its maximally mixed eigenspace. | Bias 1/√m | η > 1/3 |
| [Ordered chirality](model.md) | Receive qubits two and three. Measure them jointly with the memory to guess the sign of the Bloch volume of magnitude d > 0. | Worst-case success 1/2 + d/12 | η > 0 |

Both benchmarks permit an arbitrary initial measurement and charge every trial. The chirality benchmark allows later joint storage even when only a classical record crosses the first gap. The comparison concerns strict improvement over each task's own benchmark.

## One filter, two coefficients

Choose a strength t between zero and one. The [aligned weak measurement](memory-channels.md#amplitude-damping-rewards-a-weak-first-measurement) has Kraus operators P and PX with P the positive square root of (I + tZ)/2. The branch label specifies whether to rotate the two later specimens by X. Define

> k = √(η(1−t²)), b = η + (1−η)t, F = 2k² + b².

The weighted Bell receiver gives chirality success 1/2 + d√F/12 using only a classical record across the second gap. The spin construction uses a pair with squared Schmidt coefficients (1+t)/2 and (1−t)/2. Its three correlation lengths are k, k and b. Spreading the squared lengths equally over m axes gives spin bias √(F/m). These are two achievable scores. The coefficient √F alone need not optimize either task.

What does joint access add? In the [singlet and triplet decomposition](converse.md#the-singlet-and-triplet-blocks), the three filtered blocks after removing their common weight are kX, kY and tI + bZ. Their squares sum to (F + t²)I + 2tbZ. The [joint sign measurement](amplitude-damping-frontier.md#joint-receiver) gives success 1/2 + dg/12, where

> g = (√(2k² + (t+b)²) + √(2k² + (t−b)²))/2.

In particular g² is the larger root of the polynomial

> p(u) = u² − (F + t²)u + t²b².

At u = F this polynomial equals −2t²k². Thus g exceeds √F whenever η > 0 and 0 < t < 1. The gain over this particular Bell readout follows directly at the **same** filter strength. The stronger comparison with all staged receivers needs the [separate frontier proof](amplitude-damping-frontier.md). No optimum over staged receivers follows from this polynomial.

To compare with a classical first gap, evaluate at u = 1. Factoring gives

> p(1) = (1−t²)(1−b²−2η).

For every positive η take t sufficiently close to one from below. Then p(1) is negative and the joint coefficient exceeds one. At zero survival the memory is replaced by a fixed state. This recovers the joint threshold directly.

## Why the same argument fails for a spin label

On each spin branch the receiver is given a classical choice of **one** binary test. The trace norm selects the larger of a scalar magnitude and a single Bloch-vector length. In chirality the three blocks enter a common joint operator, so its identity term changes the spectrum through both t+b and t−b.

The [delayed-spin proof](https://github.com/GoGoKo699/Delayed-Spin-Memory/blob/5d80a992eb5a9a5269942aa6cc875efb2a1fc3a0/science/damping.md) bounds all spin encoders. Within the columns decided by Pauli measurements an orthogonal rotation concentrates the squared correlation sum on at most three directions. For 3η ≤ 1 an isometry distributes one excitation over three outputs with amplitude √η each and sends the balance to an environment. Each marginal is the required damping channel. Pairing distinct rotated spins with commuting readouts on different marginals bounds the sum of squared biases by one, including constant answers. The extension is a proof device. No physical receiver in either experiment gets three memory outputs.

Above 1/3 the derivative of F at t = 1 is 2−6η, so a small decrease in t makes F exceed one. At η = 2/5 and t = 6/11 the common construction yields F = 12/11. This demonstrates a spin gain although the linear Bloch part alone has squared Frobenius norm 24/25.

## A separating example

Set η = 1/4, t = 3/4 and d = 1. Then √F = 15/16 while g = (√681 + √57)/32. The joint receiver succeeds with probability about 0.587619, above the classical 7/12. For four uniform spin axes even the best receiver has bias 1/2, or success 3/4. Comparing the two raw success probabilities would miss the separation.

[Matrix test](../verification/README.md#late-information) · [Worked exercise](../learning/README.md#compare-the-two-readouts) · [Scientific account](README.md)
