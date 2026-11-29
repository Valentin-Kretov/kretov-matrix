# Quartet readout and ternary carry

[Projective incidence of the thirteen axes](./PROJECTIVE_INCIDENCE_OF_THIRTEEN_AXES.md)  
[Thirteen pair readouts](./THIRTEEN_PAIR_READOUT.md)

Suppose an observer receives one reading from each of the 13 quartets
and can identify which quartet produced it. Can these overlapping
records resolve an individual axis? The answer depends on what a
quartet reading retains.

## Exact reconstruction

Let each axis $i$ carry one comparable scalar reading $x_i$. For a
signed imbalance, fix the reference pole of each pair throughout the
measurement. Quartet membership itself requires no pole convention.

Define the complete shell sum and the reading of quartet $L$ by

$$
S=\sum_i x_i,\qquad b_L=\sum_{i\in L}x_i.
$$

Each axis belongs to four quartets. Summing all quartet readings
therefore determines the shell sum:

$$
\sum_L b_L=4S.
$$

Now fix axis $i$ and sum only the four readings that contain it.
Axis $i$ occurs four times. Every other axis occurs exactly once,
because each pair determines exactly one quartet. Hence

$$
\sum_{L\ni i} b_L=4x_i+\sum_{j\ne i}x_j=S+3x_i.
$$

The individual reading follows:

$$
x_i=\frac{\displaystyle\sum_{L\ni i}b_L-S}{3},
\qquad
S=\frac14\sum_L b_L.
$$

The coefficients are fixed by incidence. The reconstruction is exact
whenever the device reports these additive sums. A physical device
with another response law requires its own reconstruction test.

## What one retained trit loses

Choose two distinct quartets $A$ and $B$. They intersect in one axis:
their defining two-dimensional subspaces in $\mathbb F_3^3$ share one
one-dimensional subspace. Prepare the following ternary axis readings:

- Put $+1$ on the three axes in $A$ outside the intersection.
- Put $-1$ on the three axes in $B$ outside the intersection.
- Put zero on the shared axis and on the six remaining axes.

Quartet $A$ reads $+3$, and quartet $B$ reads $-3$. Every other
quartet reads zero. Indeed, it meets $A$ and $B$ once each. Those
two contributions either cancel at distinct axes or coincide at the
shared axis, whose reading is zero.

| Quartet | Exact reading | Balanced ternary | Lowest trit |
|---|---:|---|---|
| $A$ | $+3$ | `+0` | `0` |
| $B$ | $-3$ | `-0` | `0` |
| Each of the other eleven | $0$ | `0` | `0` |

Thus a nonzero internal pattern and the all-zero pattern produce
identical one-trit records at every quartet. A readout retaining
the carry distinguishes them.

## A finite test for the proposed readout

For axis inputs in $\{-1,0,+1\}$, each quartet sum ranges from $-4$
to $+4$. Two balanced trits represent this entire range exactly,
since their place values are three and one. A device reporting each
exact sum therefore needs only two trits per quartet. This is a
bound for this readout design, not a claim about the physical memory
of the Active Zero.

The two-quartet preparation gives a direct test. Present it and the
all-zero preparation under the same conditions. Check whether the
receiver distinguishes the events through the two nonzero carries.
If it does, record whether the distinction persists and changes a
subsequent response.
