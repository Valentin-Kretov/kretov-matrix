# Discrepancy Analysis

[Verification protocols](./VERIFICATION_PROTOCOLS.md) · [Axioms and postulates](../01_theory_core/AXIOMS_AND_POSTULATES.md) · [Shell transfer symmetry](../01_theory_core/derivations/SHELL_TRANSFER_SYMMETRY.md)

A discrepancy record identifies the claim under test, preserves the original observation, and states which explanations the available data can distinguish. The same numerical discrepancy has different implications in an exact enumeration, a simulation, and a physical measurement.

## 1. Locate the discrepancy

| Observed discrepancy | First quantity to inspect | Claim under test |
|---|---|---|
| The enumeration produces 26 shell entries, but a radial class has the wrong count. | The list of distinct ternary triples, including duplicates and omissions. | Construction of the specified shell. |
| The transfer sums to one, but some channels carry different shares. | The 26 pairs consisting of destination offset and assigned share, captured immediately after allocation. | Implementation of the equal-channel postulate. |
| The recursive construction gives the expected volume, but its retained set has a different shape. | The excluded local index in each parent cube. | Selection of the central child at each subdivision. |
| A physical detector records different amounts along different directions. | Source amount, destination readings, detector response, and assignment of readings to the same transfer event. | The proposed physical realization and its measurement assumptions. |

Several causes can coexist. Record each supported cause and identify the part of the discrepancy that remains after it is accounted for.

## 2. A discrepancy hidden by the second moment

Consider a deliberately incorrect transfer rule as a diagnostic example. Give a total of $1/3$ to each of the three radial classes and divide that third equally among the destinations in its class. This choice introduces no parameter into the Kretov Matrix. It supplies a test case for determining which checks can detect an allocation error.

| Radial class | Channels | Share per channel under the postulate | Share per channel in the test case |
|---|---:|---:|---:|
| Face centers | 6 | $1/26$ | $1/18$ |
| Edge midpoints | 12 | $1/26$ | $1/36$ |
| Vertices | 8 | $1/26$ | $1/24$ |

Both allocations preserve the full unit of transfer. Both have zero mean displacement because opposite channels receive equal shares. Cubic symmetry also makes the second moment independent of the measurement axis in both cases.

The **value** of that second moment distinguishes the two allocations. In axial step units, the squared radii of the three classes are $1,2,3$. Giving each class one third of the transfer yields

$$
\langle x^2+y^2+z^2\rangle_{\mathrm{test}}
=\frac{1+2+3}{3}=2.
$$

Coordinate symmetry then gives $\langle x^2\rangle_{\mathrm{test}}=2/3$. Equal transfer to each of the 26 channels instead gives $\langle x^2\rangle_{\mathrm{equal}}=9/13$. The exact difference is

$$
\frac{9}{13}-\frac{2}{3}=\frac{1}{39}.
$$

A check that compares axes only with one another accepts both allocations. A check against the derived value $9/13$ detects this particular error. To verify the postulate itself, inspect all 26 shares: a single moment summarizes the distribution and generally cannot recover it.

## 3. Distinguish measurement limits from a failed prediction

**Zone 1 — Measurement uncertainty.** Report the residuals with their uncertainties and correlations. A result compatible with the predicted shares at the instrument's resolution leaves smaller departures unresolved. An undocumented background effect remains a possible explanation until an independent measurement establishes its size.

**Zone 2 — Independently established conditions.** Revise a detector response, event window, or boundary condition only when calibration data or a documented observation supports the revision. Preserve the original result and the revised calculation. Under the equal-channel postulate, the share $1/26$ is fixed. Choosing new channel weights from the residuals changes the transfer law and must be identified as a separate hypothesis.

**Zone 3 — Conflict with a specified prediction.** In exact arithmetic, one simulated destination assigned a share other than $1/26$ is sufficient to establish that the recorded allocation violates the postulate. In a physical experiment, the corresponding conclusion requires an independently identified cell, a defined transfer observable, and a decision criterion fixed before the destination readings are examined. A reproducible departure meeting that criterion challenges equal transfer for the tested realization. The geometric count of the shell sites is a separate result.

## 4. Minimum discrepancy record

Preserve the following items together:

1. The exact claim tested and its predicted value.
2. The input geometry, allocation rule or apparatus, and event definition.
3. The original destination records, including missing readings and how they were handled.
4. The calculation from those records to the reported discrepancy.
5. Any independently supported correction, with its source and its effect on the result.
6. The conclusion at the scope justified by the test, including explanations the available data leave open.
