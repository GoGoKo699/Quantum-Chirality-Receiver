# Quantum Chirality Receiver

**How much quantum memory does a receiver need to tell whether three arriving qubits form a right-handed or left-handed Bloch triad?**

The source sends one specimen of each qubit in order. Their Bloch vectors share an unknown orientation. The receiver reports the sign of their scalar triple product. For **any calibrated qubit memory**, the [joint readout test](science/affine-memory.md) depends on the linear part of the channel and the direction in which it moves the center of the Bloch ball. With Bloch action $`r\mapsto Tr+c`$, a strict gain over a classical first record is possible exactly when

```math
\lVert T\rVert_F^2+\lVert c\rVert^2+2\lVert T^{\mathsf T}c\rVert\gt1.
```

The receiver uses a two-outcome filter before storage and may keep the first pair until the third arrival. Turning a drift of length 0.22 from one principal axis to another [switches the gain off](science/affine-memory.md#same-contraction-opposite-decisions) at unchanged contractions.

## When the memory preserves the center

For absolute volume $`d\gt 0`$ and a calibrated unital qubit memory with Bloch matrix $`T`$, the exact worst-case success probability is

```math
P^\star(d,T)=\frac12+\frac d{12}\max\{1,\lVert T\rVert_F\}.
```

The decision uses one pass through the source. If the channel crosses the threshold $`\lVert T\rVert_F\gt 1`$, store the first qubit, make a Bell measurement when the second arrives, then use its outcome to choose how to measure the third. Only a classical record spans the second gap. If the first gap carries just a classical record, later quantum storage cannot improve the score.

| Receiver or memory | Supported result |
|---|---|
| Classical record across the first gap | Optimum $`1/2+d/12`$, even with unrestricted later storage |
| Ideal first-gap qubit | Joint-measurement optimum $`1/2+d/(4\sqrt3)`$ |
| Depolarizing first-gap qubit | Strict gain at visibility above $`1/\sqrt3`$ |
| Calibrated unital qubit memory | Strict gain exactly when channel unitarity exceeds $`1/3`$ |
| Amplitude damping | Joint storage through the second gap strictly improves on every staged receiver for $`0\lt\eta\lt1`$ |

The [channel examples](science/memory-channels.md) give two memories with the same average fidelity and different decision scores.

## Amplitude damping across the first gap

With one calibrated damping channel across the first gap, the [exact joint score](science/amplitude-damping-frontier.md#score-and-resources) comes from a weak measurement aligned with the damping axis and a final measurement on all three available qubits. At every survival probability between zero and one, this score requires quantum storage through the second gap. The [weighted Bell receiver](science/memory-channels.md#amplitude-damping-rewards-a-weak-first-measurement) uses only a classical record there and beats immediate readout and plain storage when survival exceeds one third.

## Why the later information matters

At survival 1/4 this memory helps a joint chirality receiver but gives **no advantage** in [Delayed Spin Memory](https://github.com/GoGoKo699/Delayed-Spin-Memory), where a classical label specifies one of at least four anticommuting axes. With uniform axes, spin readout gains exactly above survival 1/3. Joint chirality gains at every positive survival.

The [comparison at a common filter strength](science/delayed-spin.md) explains why the thresholds separate. With unit volume and survival 1/4, one explicit receiver reaches 58.7619% success against 58.3333% with a classical first gap.

## Polarization loss across the first gap

A four-carrier spin-zero memory gives an exact comparison at fixed survival masks. If both polarization transmissivities are positive, a weak first measurement and a staged receiver improve on the classical-first-gap score. At transmissivities $`(x,y)=(0.490,0.509)`$, retaining the two-survivor spin tag beats a receiver that retains every loss mask and may measure jointly in the last slot. The link has zero robust quantum capacity at that spectrum. [Decision theorem](science/flagged-polarization-memory.md) · [Quantum Polarization Loss Coding](https://github.com/GoGoKo699/Quantum-Polarization-Loss-Coding)

## Three outputs from a hidden channel

At visibility 0.75 a depolarizing qubit helps with a mirror triple. In the three-call experiment from [Qubit Channel Handedness](https://github.com/GoGoKo699/Qubit-Channel-Handedness), the same memory only ties a classical first record. The [channel-output analysis](science/channel-outputs.md) shows why the chirality measurement misses the sign and how fixed product probes raise the threshold to approximately 0.870698568.

## Read the science

| Start here | What it covers |
|---|---|
| [Source and theorem](science/model.md) | The unknown frame, decision task and allowed memory |
| [All affine memories](science/affine-memory.md) | Exact joint score, strict gain criterion and drift example |
| [Receiver](science/receiver.md) | The two Bell settings and one-qubit feed-forward |
| [Converse](science/converse.md) | The unital minimax bound for arbitrary first-slot instruments |
| [Amplitude damping](science/amplitude-damping-frontier.md) | The exact joint score and the strict separation between storage schedules |
| [Flagged polarization memory](science/flagged-polarization-memory.md) | Exact staged optimum and the value of the two-survivor spin tag |
| [Related work](references/RELATED_WORK.md) | Prior chirality measurements, noisy storage, and channel unitarity |

## Learn the framework

The [learning route](learning/README.md) uses Bartlett, Rudolph and Spekkens's *Reference frames, superselection rules, and quantum information* (2007). The [source bridge](learning/BARTLETT_RUDOLPH_SPEKKENS_BRIDGE.md) and [30 milestones](learning/MILESTONES.md) connect collective rotations and spin multiplicity to the receiver.

## Reproduce the checks

```sh
python -m pip install -r verification/requirements.txt
python verification/verify.py
python verification/verify_affine.py
python verification/verify_flagged_polarization.py
python verification/verify_channel_outputs.py
python verification/check_delayed_spin.py
```

The [verification guide](verification/README.md) describes the finite matrix checks. The [proofs](science/README.md) establish the claims across the stated parameter ranges. The qubit-memory results use a calibrated channel. The polarization-memory result uses one common filter with known transmissivities and unknown axes. All three settings assume ideal local operations.

## When the memory axes are uncertain

An uncalibrated unital memory gives uniform chirality advantage exactly when the convex hull of its possible Bloch matrices stays outside the unit Frobenius ball.

[Derivation and scope](science/uncertain-memory.md) · [Worked example](learning/README.md#uncertain-memory) · [Finite check](verification/check_uncertain_memory.py)

## Purpose and contact

This repository serves as a record of the work and a guide for the author's self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
