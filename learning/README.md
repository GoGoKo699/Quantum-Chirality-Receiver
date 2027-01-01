# Learn the receiver

Start with three qubits, each prepared once and delivered in sequence. Their Bloch vectors form an ordered triple. We want the sign of its oriented volume from a single triplet, in a lab whose axes need not match the source's. The route follows what can be learned at each arrival and what survives between arrivals.

| Route | Read |
|---|---|
| Source sections and worked examples | [Bartlett–Rudolph–Spekkens bridge](BARTLETT_RUDOLPH_SPEKKENS_BRIDGE.md) |
| Complete understanding map | [30 milestones](MILESTONES.md) |
| Exact statements, proofs, and receiver construction | [Scientific account](../science/README.md) |

The milestones move from one-qubit states and measurements through the two temporal gaps. [M29](MILESTONES.md#m29-amplitude-damping-and-weak-measurement) uses amplitude damping to ask when the second gap itself needs quantum storage.

The earlier [linear algebra and discrimination notes](WATROUS_BRIDGE.md) give additional examples for the unital theorem.

[M27](MILESTONES.md#m27-interpreting-the-threshold) and the [bias example](BARTLETT_RUDOLPH_SPEKKENS_BRIDGE.md#a-bias-that-survives-averaging) extend the analysis to calibrated channels that shift the Bloch-ball center.

<a name="uncertain-memory"></a>

## When the memory axes are uncertain

A noiseless memory can apply any rotation through at most 90 degrees about an unknown axis. Does it still beat a classical record? Compare a 60-degree cap.

**Solution.** At 90 degrees the isotropic average has Bloch matrix I/3 and Frobenius norm below one. At 60 degrees it has matrix 2I/3, whose norm exceeds one. A single calibrated rotation would be reversible in either case.

[Full argument](../science/uncertain-memory.md) · [Check the calculation](../verification/check_uncertain_memory.py)
