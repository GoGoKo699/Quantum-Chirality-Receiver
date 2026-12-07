# How amplitude damping makes the second gap matter

One calibrated amplitude-damping memory is available across the first gap of the [three-arrival handedness test](model.md). The receiver attains a strictly higher minimax score when it may retain its quantum registers through the second gap. This holds at every survival probability strictly between zero and one.

## Score and resources

The source sends three ordered qubits once each. Their Bloch vectors have a common unknown orientation and scalar triple product of magnitude $`d>0`$. The receiver gives one decision per trial. Its arbitrary first-slot instrument leaves a classical record and at most one qubit, which passes through the calibrated channel. There is no quantum bypass or access to the environment. Local operations and classical records are ideal. A joint receiver can retain the memory output and the second specimen until the third arrives. A staged receiver measures the first two available systems in slot two and carries only a classical record from then on.

At survival $`\eta\in[0,1]`$, put $`b=\eta+(1-\eta)t`$ for filter strength $`t\in[0,1]`$. The exact joint minimax probability is $`1/2+dH_{\mathrm j}(\eta)/12`$, where

```math
\begin{aligned}
g_\eta(t)&=\tfrac12\bigl(\sqrt{2\eta(1-t^2)+(t+b)^2}
                       +\sqrt{2\eta(1-t^2)+(t-b)^2}\bigr),\\
H_{\mathrm j}(\eta)&=\max_{0\le t\le1}g_\eta(t).
\end{aligned}
```

For $`0<\eta<1`$ the optimum is strictly above both immediate measurement and plain storage, and the staged minimax probability is strictly smaller than the joint probability. For a promise $`|V|\ge d`$ the same conclusions hold, with least volume $`d`$. At $`\eta=0`$ the two timing classes both attain the immediate-measurement coefficient of one. At $`\eta=1`$ they both attain the ideal coefficient $`\sqrt3`$.

At $`\eta=2/5`$, for example, the joint coefficient is about $`1.153526`$, attained at strength about $`0.777855`$. Immediate measurement gives one. The [weighted Bell receiver](memory-channels.md#amplitude-damping-rewards-a-weak-first-measurement) attains $`\sqrt{12/11}`$ with a classical second gap. Its score is a lower bound on the staged optimum.

## Optimizing the first instrument

The [rotation prior and singlet–triplet identity](converse.md) reduce the decision to the hypothesis difference $`d\chi/24`$. Refine the first classical record to individual Kraus operators. In a branch of weight $`s=\mathrm{Tr}(K^\dagger K)/2`$, write

```math
K=\sqrt{s(I+t\,n\cdot\sigma)}\,U,\qquad
M=\sqrt{1-t^2}\,I_3+(1-\sqrt{1-t^2})nn^{\mathsf T},
```

where $`n`$ is a unit vector. The weights sum to one. The common-rotation invariance of $`\chi`$ allows the right unitary $`U`$ to be absorbed as a rotation on the last two specimens. This preserves either timing class. An immediate measurement can be represented by rank-one Kraus operators that prepare a fixed memory input and retain their classical record.

Write $`c=1-\eta`$ and $`T=\operatorname{diag}(\sqrt\eta,\sqrt\eta,\eta)`$. The channel maps a Bloch vector $`r`$ to $`Tr+c e_z`$. After suppressing the factor $`s`$, the three first-register operators are

```math
B_i=t n_i I+\bigl(TMe_i+t c n_i e_z\bigr)\cdot\sigma.
```

Let $`p=\lVert Tn+t c e_z\rVert^2`$, $`R=(1-t^2)(\lVert T\rVert_F^2-\lVert Tn\rVert^2)`$, and $`a=R+p+t^2`$. Multiplication of the Pauli operators gives

```math
\sum_i B_i^2=aI+2t(Tn+t c e_z)\cdot\sigma.
```

For a normalized branch, the joint readout coefficient is therefore

```math
g(t,n)=\tfrac12\bigl(\sqrt{R+(t+\sqrt p)^2}
                        +\sqrt{R+(t-\sqrt p)^2}\bigr),\qquad
g(t,n)^2=\tfrac12\bigl(a+\sqrt{a^2-4t^2p}\bigr).
```

The total coefficient is a weighted average over branches, so it is bounded by the largest branch coefficient. To maximize the latter, write $`z=n\cdot e_z`$. Then

```math
R=(1-t^2)(\eta+\eta^2+\eta c z^2),\qquad
p=\eta-\eta c z^2+2tc\eta z+t^2c^2.
```

The first expression for $`g(t,n)`$ increases with $`R`$ and is nondecreasing in $`\sqrt p`$ by even convexity as a function of $`\sqrt p`$. Replacing $`z`$ by $`|z|`$ leaves $`R`$ unchanged and can only increase $`p`$. On $`[0,t]`$, both $`R`$ and $`p`$ increase. On $`[t,1]`$, $`a`$ increases with derivative $`2tc\eta(1-tz)`$, while $`p`$ decreases. The expression for $`g(t,n)^2`$ then increases. For $`0<\eta,t<1`$ these comparisons make the axis $`n=e_z`$ the unique optimum. For $`t=0`$ the axis drops out. For $`t=1`$ the coefficient is one, since $`R=0`$ and the channel maps a unit Bloch vector inside the unit ball. The aligned branch gives the formula for $`g_\eta(t)`$.

For $`0<\eta<1`$, every maximizing strength is interior. At $`t=0`$, the derivative is $`\eta(1-\eta)/\sqrt{2\eta+\eta^2}>0`$. As $`t`$ approaches one from below, the second square root is $`2\sqrt{\eta(1-t)}+O((1-t)^{3/2})`$ and the first is $`2+O(1-t)`$. Thus strengths just below one improve on the value at one.

## Joint receiver

Choose a maximizing strength. At the first slot use outcomes with Kraus operators $`P`$ and $`PX`$, where $`P=\sqrt{(I+tZ)/2}`$. These operators use the same aligned filter and their effects sum to identity. Retain the outcome. In the second outcome apply $`X`$ to the two later specimens as they arrive. Store the channel output and specimen two until specimen three arrives.

With $`k=\sqrt{\eta(1-t^2)}`$ and the [singlet–triplet operators](converse.md#the-singlet-and-triplet-blocks) $`A_i`$ acting on specimens two and three, measure the sign of

```math
H=kX\otimes A_x+kY\otimes A_y+(tI+bZ)\otimes A_z .
```

On the kernel, make a fair decision. This is the Helstrom readout of each aligned branch for the rotation prior. The pullback of its observable is odd under complex conjugation. Each term of $`H`$ is odd, and the channel, first filters and branch controls are real in the computational basis. Apply one uniformly random proper signed-axis rotation to all three specimens as they arrive. These [24 rotations](../verification/verify.py) reproduce the first three rotation moments. Their twirl preserves the coefficient along $`\chi`$, removes one-body terms and leaves only identity and pair dot products besides $`\chi`$. Those other terms are even under conjugation and have zero coefficients. The resulting decision observable is $`H_{\mathrm j}(\eta)\chi/6`$, which yields the prior-optimal score at every orientation.

## Why a classical second gap loses

It suffices to rule out staged attainment on each aligned joint-maximizing branch. Write

```math
\ell=\sqrt{2k^2+(t+b)^2},\qquad m=\sqrt{2k^2+(t-b)^2}.
```

In that branch, $`B_x=kX`$, $`B_y=kY`$ and $`B_z=tI+bZ`$. Let $`|s_0\rangle`$ denote the singlet of specimens two and three. The triplet states are $`|T_i\rangle=\mathrm i(I\otimes\sigma_i)|s_0\rangle`$. For memory basis label $`h\in\{0,1\}`$, define $`\lambda_0=\ell`$, $`\lambda_1=m`$. The support of $`H`$ has eigenvalues $`\pm2\lambda_h`$ and normalized eigenvectors

```math
|\phi_{h,\pm}\rangle
=\frac1{\sqrt2}\left(
 |h\rangle|s_0\rangle
 \ \pm\ \lambda_h^{-1}\sum_i B_i|h\rangle |T_i\rangle
\right).
```

Refine the slot-two POVM to rank-one effects, giving the last measuring slot the refined label. For an effect proportional to $`|\psi\rangle\langle\psi|`$ on the first pair, the optimal third-slot decision can be taken to be a Pauli observable $`D_r=r\cdot\sigma`$ for a unit vector $`r`$. Any identity component has zero trace against the branch difference, whose third register is traceless term by term.

To attain the joint value, every nonzero refined effect would have to send the positive and negative eigenvectors to the respective $`+1`$ and $`-1`$ subspaces of $`D_r`$ on the third qubit. Indeed, the contribution of each eigenspace to the trace deficit against the sign observable is nonnegative separately, and all supported eigenvalues are nonzero. Set $`a_h=(\langle\psi|\otimes I)(|h\rangle|s_0\rangle)`$. After slicing by $`\langle\psi|`$, the triplet term gives $`v_h=\mathrm i\sum_{i,h'} (B_i)_{h'h}\sigma_i a_{h'}/\lambda_h`$, so the two conditions are equivalent to $`v_h=D_r a_h`$. Thus the stacked $`a_h`$ must lie in the kernel of the matrix

```math
\mathcal M(r)
=\operatorname{diag}(\ell,m)\otimes D_r-\mathrm i\sum_i B_i^{\mathsf T}\otimes\sigma_i .
```

The stack cannot vanish for a nonzero $`\psi`$ because the singlet is maximally entangled. Simultaneous rotations about the damping axis preserve $`H`$, so write $`D_r=\sqrt{1-u^2}X+uZ`$ where $`u=r\cdot e_z`$. The diagonal blocks of $`\mathcal M`$ are $`\ell D_r-\mathrm i(t+b)Z`$ and $`mD_r-\mathrm i(t-b)Z`$. The upper and lower off-diagonal blocks are respectively $`-\mathrm i k(X+\mathrm iY)`$ and $`-\mathrm i k(X-\mathrm iY)`$. Expanding and substituting the squared values of $`\ell,m`$ gives

```math
\det\mathcal M(r)=
4(k^2-\ell m u^2)(k^2+t^2-b^2)
-8\mathrm i b k^2 u(\ell-m).
```

At an interior joint optimum, $`bk^2(\ell-m)>0`$. The imaginary part can vanish only at $`u=0`$, where the real part is strictly positive because $`k^2+t^2-b^2=\eta(1-\eta)(1-t)^2`$. Thus no nonzero refined effect can saturate the joint score at such a branch.

The strict bound persists after optimizing over all early instruments and arbitrary classical records. The staged single-branch strategies have a compact representation. Normalize each refined pair effect to a unit-vector projector and use its trace divided by four as a probability weight. Each such projector, with its final axis, contributes a projector and one scalar score in the convex hull of a compact set. The projector must average to $`I_4/4`$. Its Hermitian trace-one affine space has real dimension fifteen, so including the score gives at most sixteen dimensions, and seventeen atoms suffice to represent every attainable average. This remains true for continuous records. Taking the strength and filter axis over their compact domains gives a staged branch maximum. A branch attaining the joint maximum would have to be an aligned interior maximizer and saturate its Helstrom bound, which the determinant rules out. The average over the first record is bounded by this strict branch maximum. The staged result gives a strict separation and leaves the exact value of the staged curve open.

See the [matrix checks](../verification/README.md#amplitude-damping) and [comparison with earlier local-discrimination results](../references/RELATED_WORK.md#amplitude-damping-and-the-second-gap).
