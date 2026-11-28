# Verification Protocols

[Axioms and postulates](../01_theory_core/AXIOMS_AND_POSTULATES.md) · [Shell transfer symmetry](../01_theory_core/derivations/SHELL_TRANSFER_SYMMETRY.md) · [Recursive shell dimension](../01_theory_core/derivations/RECURSIVE_SHELL_DIMENSION.md)

Each protocol identifies its input, the quantity to calculate, and the result implied by the stated premises. For an implementation check, generate the data from the model and compare them with the reference values below. Entering a reference value directly as program output defeats the check.

## 1. Enumerate one ternary cell

**Input.** Generate all triples $(x,y,z)$ with each coordinate drawn independently from $\{-1,0,+1\}$. Identify the center by its coordinates. For every other triple, compute $k=x^2+y^2+z^2$ and locate its opposite $(-x,-y,-z)$.

| Quantity to check | Exact result |
|---|---:|
| Distinct coordinate triples | 27 |
| Occurrences of $(0,0,0)$ | 1 |
| Shell sites with $k=1,2,3$ | 6, 12, 8 respectively |
| Unordered opposite pairs | 13 |
| Sum of the 26 shell displacement vectors | $(0,0,0)$ |

Count distinct triples as well as generated entries. A duplicated destination and an omitted destination can leave the entry count unchanged.

## 2. Verify one equal outward transfer

**Input.** Start with one unit at the center. Apply the equal-channel postulate once. Record each destination offset $v$ and its assigned quantity $q_v$ before any subsequent transfer. The observation is indexed by transfer event; a common arrival time is not required.

For a unit direction $u$, calculate the projected moment of order $m$ directly from the recorded destinations:

$$
M_m(u)=\sum_{v\in S}q_v(u\cdot v)^m.
$$

Use the axial direction $e=(1,0,0)$ and the edge-midpoint direction $d=(1,1,0)/\sqrt{2}$. Displacements are expressed in axial lattice steps.

| Quantity calculated from the transfer record | Exact result |
|---|---:|
| Quantity at each of the 26 destinations | $1/26$ |
| Sum over all destinations | $1$ |
| Totals at squared distances 1, 2, 3 | $3/13,\ 6/13,\ 4/13$ |
| Weighted mean displacement | $(0,0,0)$ |
| Second moments $M_2(e)$ and $M_2(d)$ | $9/13$ each |
| Fourth moments $M_4(e)$ and $M_4(d)$ | $9/13$ and $27/26$, respectively |

The individual shares are the direct test of the postulate. The class totals check how destinations were grouped. The projected moments check how their coordinates entered the calculation. For the diagonal direction, even powers can be evaluated exactly as $(d\cdot v)^2=(x+y)^2/2$ and $(d\cdot v)^4=(x+y)^4/4$.

## 3. Verify recursive shell selection

**Input.** Begin with a unit cube. Subdivide every retained parent into 27 congruent children. For each parent, record the local ternary index of every retained child. The recursive premise excludes exactly the local index $(0,0,0)$ in each parent.

| Level | Retained children at this level | Side length of each | Total retained volume |
|---:|---:|---:|---:|
| 1 | 26 | $1/3$ | $26/27$ |
| 2 | 676 | $1/9$ | $676/729$ |
| 3 | 17,576 | $1/27$ | $17576/19683$ |

Inspect the retained indices as well as the counts. Removing a corner in place of the center produces the same count and volume at every level while generating a different set. These finite checks verify the subdivision procedure; the limiting dimension follows from the covering argument in [Recursive shell dimension](../01_theory_core/derivations/RECURSIVE_SHELL_DIMENSION.md).

## 4. Physical test of the equal-channel postulate

The postulate makes a conditional prediction. If a physical system realizes the proposed cell, and an observable measures the quantity assigned during one outward transfer, the 26 channel shares should be equal. A test requires the following choices to be fixed before examining the result:

1. Identify the physical cell, its center, its orientation, and its 26 destinations independently of the measured shares.
2. Define the transferred quantity and its unit. Record the source amount $Q_{\mathrm{out}}>0$ independently of the destination readings $Q_v$.
3. Specify how each reading is attributed to the same transfer event. Account for propagation delays, background, and detector response using independently characterized measurements.
4. Compare each ratio $Q_v/Q_{\mathrm{out}}$ with $1/26$. Also compare their sum with $1$. Normalizing only by the sum of the destination readings would hide a common loss across all channels.
5. Report the residuals and their uncertainties for individual channels and for each radial class. Set the decision criterion from the measurement design, including correlations introduced by the shared source reading.

The present axioms provide the target ratios. The physical carrier, detector, and uncertainty model remain unspecified. A numerical implementation can therefore be checked now. An experimental threshold requires a defined apparatus and observable.

## 5. Scope of a discrepancy

A wrong count in Protocol 1 identifies an error in constructing or enumerating the specified cell. A wrong share in Protocol 2 identifies a departure from equal transfer in that implementation. A reproducible physical discrepancy in Protocol 4, with the cell identification and measurement assumptions independently supported, challenges the equal-channel postulate for that realization.

The geometric count of 26 directions and the physical assignment of equal shares are distinct claims. The verification record must identify which claim the observation tests.
