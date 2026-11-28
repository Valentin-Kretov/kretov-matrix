# Reconstructing Transfer Across the Three Radial Classes

[Shell transfer symmetry](./SHELL_TRANSFER_SYMMETRY.md) · [Verification protocols](../../03_verification_and_falsification/VERIFICATION_PROTOCOLS.md) · [Discrepancy analysis](../../03_verification_and_falsification/DISCREPANCY_ANALYSIS.md)

For one completed outward transfer, let $q_v$ be the fraction of the source quantity assigned to shell destination $v$. Assume that all destinations belong to the specified ternary shell and that the recorded fractions account for the full transfer:

$$
q_v\geq 0,\qquad \sum_{v\in S}q_v=1.
$$

Individual shares may differ. The question is how much of their distribution can be recovered from radial information alone.

## 1. The ternary shell supplies exactly three radial values

Write $v=(x,y,z)$ in axial step units. Its squared distance from the center is

$$
k(v)=x^2+y^2+z^2.
$$

On the shell, $k$ counts the nonzero coordinates, so its only possible values are $1$, $2$, and $3$. Denote the total shares at those values by $F$ for face centers, $E$ for edge midpoints, and $V$ for vertices.

Define two observables from the same transfer record:

$$
A=\sum_{v\in S}q_v\,k(v),\qquad
B=\sum_{v\in S}q_v\,k(v)^2.
$$

In terms of distance, $A$ is the mean squared radius and $B$ is the mean fourth power of the radius. The square in $B$ is taken at each destination before averaging.

## 2. Exact reconstruction

Group the contributions by squared radius:

$$
\begin{aligned}
F+E+V &= 1,\\
F+2E+3V &= A,\\
F+4E+9V &= B.
\end{aligned}
$$

The following combinations isolate one class at a time. Their coefficients are fixed by the three allowed values of $k$.

| Expression | At $k=1$ | At $k=2$ | At $k=3$ |
|---|---:|---:|---:|
| $(k-2)(k-3)/2$ | 1 | 0 | 0 |
| $(k-1)(3-k)$ | 0 | 1 | 0 |
| $(k-1)(k-2)/2$ | 0 | 0 | 1 |

Averaging each row with the destination shares gives the inverse formulas:

$$
F=\frac{B-5A+6}{2},\qquad
E=4A-B-3,\qquad
V=\frac{B-3A+2}{2}.
$$

These equations recover the class totals even when channels within a class carry unequal shares. The derivation uses the three-point radial support and normalization. It imposes no linear approximation on the dynamics that produced the transfer.

## 3. Check against the equal-channel postulate

With $q_v=1/26$, the three squared radii occur with multiplicities $6$, $12$, and $8$. Direct enumeration gives

$$
A=\frac{6+12\cdot2+8\cdot3}{26}=\frac{27}{13},
\qquad
B=\frac{6+12\cdot4+8\cdot9}{26}=\frac{63}{13}.
$$

Substitution into the inverse formulas yields

$$
(F,E,V)=\left(\frac3{13},\frac6{13},\frac4{13}\right).
$$

This gives two independent calculation paths for an implementation check. One path groups destination shares by class. The other accumulates $A$ and $B$ from individual offsets and reconstructs the three totals. Both paths must return the same result for the same complete record.

## 4. What radial data cannot resolve

Consider two allocations of one unit among face centers. In the first, all six face centers receive $1/6$. In the second, the two opposite face centers on the $x$-axis each receive $1/2$. Both allocations have zero mean displacement. Every occupied destination has $k=1$, so both give $A=B=1$ and the reconstruction correctly returns $(F,E,V)=(1,0,0)$.

Their directional behavior differs. The mean squared projection onto the $x$-axis is $1/3$ for the first allocation and $1$ for the second. Even measuring every radial moment would leave these allocations indistinguishable: their entire radial distributions coincide.

The same limitation applies when all three classes are populated. Agreement with the predicted $F,E,V$ verifies the three class totals. Testing equality of the 26 individual shares requires direction-resolved observations.

## 5. Applicability to a measurement

Keep the source normalization and the destination record separate. If the observed destinations account for less than the independently measured source transfer, report the missing fraction before applying the normalized formulas. Rescaling incomplete readings to sum to one can conceal a loss concentrated in one radial class.

For an exact normalized record supported on the stated shell, the three reconstructed shares must be nonnegative. A negative reconstructed share is a consistency failure of the inputs or premises. For measured moments, assess their joint uncertainty before attributing the discrepancy to the shell model.
