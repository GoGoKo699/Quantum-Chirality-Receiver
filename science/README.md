# Scientific account

The receiver estimates one bit from an ordered stream of three qubits. For a general qubit memory, the joint receiver benefits from a displacement along a strongly transmitted axis. The [affine theorem](affine-memory.md) determines exactly when the memory helps. A calibrated unital memory across the first arrival gap improves the worst-case score exactly when the Frobenius norm of its Bloch matrix exceeds one. One Bell measurement at the second arrival and one local measurement at the third attain the optimum.

| Read | Result |
|---|---|
| [Model and theorem](model.md) | Source promises, causal access, score, and the exact unital result |
| [Instrument converse](converse.md) | Rotational prior, singlet-triplet blocks, and the bound over arbitrary first measurements |
| [General qubit memory](affine-memory.md) | Optimal joint decision and the direction-sensitive gain criterion |
| [Staged receiver](receiver.md) | Immediate Pauli strategy, weighted Bell circuit, and channel-axis symmetrization |
| [Memory channels](memory-channels.md) | Unitarity, same-fidelity examples, and a staged amplitude-damping receiver |
| [Amplitude damping](amplitude-damping-frontier.md) | Exact joint score and a strict advantage from second-gap quantum storage |
| [A late spin question](delayed-spin.md) | A common filter and different damping thresholds for delayed spin and joint chirality readout |
| [Flagged polarization memory](flagged-polarization-memory.md) | One four-carrier block, optimal staged receiver and exact spin-tag comparison |
| [Three channel outputs](channel-outputs.md) | Why fixed laboratory probes change the depolarizing threshold for joint readout |
| [Related work](../references/RELATED_WORK.md) | Attribution and problem comparisons |
| [Verification](../verification/README.md) | Reproduction of operator identities and numerical checks |

The unital and amplitude-damping theorems assume an exactly known, fixed memory map and ideal receiver operations. The amplitude-damping result compares the two second-gap storage schedules using the same first-gap channel.
The [flagged-memory result](flagged-polarization-memory.md) assumes known transmissivities, unknown filter axes shared within the block, and a fixed spin-zero encoder and Schur decoder. Its comparison keeps every labeled survival mask in both receivers.

## [When the memory axes are uncertain](uncertain-memory.md)

An uncalibrated unital memory gives uniform chirality advantage exactly when the convex hull of its possible Bloch matrices stays outside the unit Frobenius ball.
