# When the three qubits come from a channel

A memory with visibility 0.75 improves the [mirror-triple decision](model.md). The same memory gives **no gain** when the bit labels a channel and its conjugate in the three-call example below. The difference comes from which axes the laboratory controls.

## The experiment

Choose three product probes with Bloch vectors $`x,y,z`$ before any call. One hidden Haar rotation $`R`$ acts at both ports throughout the block. With equal priors, the output for a probe $`u`$ has Bloch vector

```math
b_\pm(u)=t R(M R^{\mathsf T}u\pm e_2),\qquad
M=\begin{pmatrix}0&1&0\\1&0&-1\\0&1&0\end{pmatrix},
\qquad 0\lt t\le 1/10.
```

Here $`e_2`$ is the second Cartesian unit vector. The conjugate alternative uses the equivalent sign reversal of the displacement under the hidden rotation. The receiver knows the probes and the channel pair. Only a classical record and one qubit with depolarizing visibility $`0\le\lambda\le1`$ may carry information from the first output across the first gap. The receiver can measure the memory and both later outputs jointly and must answer every time. Success is averaged over the sign and the hidden frame.

## Why the chirality measurement is blind

In the [mirror-triple converse](converse.md#a-rotational-prior), averaging the source leaves a difference proportional to the chirality observable $`\chi`$. Here the fixed laboratory probes enter **inside** the rotation average. Let $`\Delta`$ be the difference of the two averaged output states. The expectation of $`\chi`$ on a product triple is its oriented volume. Subtracting the first column from the other two gives

```math
\mathrm{Tr}(\chi\Delta)=2t^3\,\mathbb E_R
\det[e_2, M R^{\mathsf T}(y-x),M R^{\mathsf T}(z-x)]=0.
```

Indeed the cross product of the two rotated differences is $`R^{\mathsf T}((y-x)\times(z-x))`$, of mean zero. Applying $`M`$ to both factors acts on their cross product by its fixed cofactor matrix, even for singular $`M`$.

The one- and two-output marginals agree by the three-call threshold. Thus only three-body Pauli terms survive in $`\Delta`$. A further common rotation average of the outputs would project those terms onto $`\chi`$ and erase the entire signal. Retaining the probe directions lets the receiver use the remaining correlations.

## What transfers to the receiver

The [first-instrument reduction](converse.md#an-arbitrary-instrument-before-a-unital-memory) still permits refining the record to one Kraus operator per outcome. Depolarizing noise commutes with output unitaries, so a positive filter suffices in each branch. Its axis relative to the probes now matters. The joint decision uses the positive and negative eigenspaces of the resulting branch difference. For unnormalized branch differences $`\Delta_j`$, its success is $`1/2+\sum_j\lVert\Delta_j\rVert_1/4`$. Plain storage multiplies $`\Delta`$ by $`\lambda`$ because tracing out the first output gives zero.

The [three-call theorem and certificates in Qubit Channel Handedness](https://github.com/GoGoKo699/Qubit-Channel-Handedness/blob/812994b0df12df177586c3642a027a9c2784639f/science/visibility.md) optimize over probes, filter strengths and axes. Define

```math
G(r)=4\sqrt{r(1-r)}+\sqrt{37r-34r^2},\qquad
G_* = \max_{0\le r\le1}G(r).
```

| First gap | Probes and readout | Coefficient of $`t^3`$ above one half |
|---|---|---|
| Classical | Unit probes with all pairwise inner products $`1/4`$. Measure along $`y-z`$ and use the outcome to choose the final pair measurement. | $`9/40`$ |
| Plain storage | Unit probes with common polar cosine $`\sqrt{1-r}`$ and azimuths separated by 120°. Maximize $`G`$ and read all three qubits jointly. | $`\lambda G_*/20`$ |

The larger coefficient is optimal even allowing partial measurement before storage. The success formula is exactly cubic because all lower orders cancel. Strict gain begins at

```math
\lambda\gt\frac{9}{2G_*}\simeq0.870698568.
```

Equality gives a tie. This result uses fixed product probes and joint final access. It gives no threshold for adaptive or entangled channel probes or for a compulsory classical second gap. The [matrix check](../verification/verify_channel_outputs.py) compares the two receivers directly.
