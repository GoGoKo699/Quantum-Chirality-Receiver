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

## Compare the two readouts

Use John Watrous, *The Theory of Quantum Information*, 2018 author manuscript, [§2.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf#page=20) for Kraus representations and [§3.1.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf#page=2) for binary discrimination. The [earlier bridge](WATROUS_BRIDGE.md) applies the trace norm to the orientation average. Now ask which registers that norm acts on.

**Exercise.** At survival 1/4 and filter strength 3/4, what prediction would you make if you used only the length of the three filter weights? Test that prediction against a joint measurement of the memory and both later qubits.

**Calculation.** The length is 15/16, below the classical coefficient one. The filtered z block also contains a scalar term. In the joint calculation the sum of the three squared blocks has eigenvalues 681/256 and 57/256. The mean of their square roots exceeds one. A late spin label only asks for one binary decision on the stored qubit, so the same spectral calculation does not describe it. The [comparison](../science/delayed-spin.md) shows where the two descriptions part company.

[Check the physical input triples](../verification/check_delayed_spin.py) · [Return to M29](MILESTONES.md#m29-amplitude-damping-and-weak-measurement)
