# Relative polarity from geometric comparisons

[Pole conventions](../../03_verification_and_falsification/POLE_CONVENTION_AND_READOUT.md)  
[Thirteen pair readouts](./THIRTEEN_PAIR_READOUT.md)

Can an internal focus compare the orientations of active pairs without
assigning one physical pole the role of an absolute positive pole?
Consider a receiver that identifies the active axes and registers the
Euclidean scalar products of their directed imbalances. The following
result specifies exactly what such a receiver can recover.

## A comparison that survives pole renaming

Choose a representative $p_i$ for each axis. Write its imbalance as
$x_i\in\{-1,0,+1\}$. The directed contribution is $v_i=x_i p_i$.
Renaming the poles changes the signs of both factors and preserves
$v_i$. The pairwise observable is

$$
C_{ij}=v_i\cdot v_j=x_i x_j(p_i\cdot p_j).
$$

These are ordinary integer dot products of the ternary coordinates.
Reducing them modulo three would define a different readout.

For two active, nonperpendicular axes, the known geometry and measured
comparison determine the product of the signs:

$$
x_i x_j=\frac{C_{ij}}{p_i\cdot p_j}.
$$

For perpendicular axes the denominator and the reading both vanish.
That pair supplies no direct sign constraint.

## Reconstruction and its exact ambiguity

Join two active axes whenever their geometric dot product is nonzero.
In each connected component choose one temporary reference sign.
The measured products then determine all other signs along paths.

To see exactly what remains undetermined, compare two assignments
$x$ and $x'$ with identical readings. At each active axis define
$r_i=x'_i/x_i$. Along every comparison link, $r_i r_j=1$, so the
ratio is constant throughout each component. Conversely, reversing
all signs in one component preserves every reading: internal products
retain their signs, and cross-component products are zero.

Thus a support with $c$ components admits exactly $2^c$ compatible
sign assignments in a fixed coordinate convention. With all 13 axes
active the graph is connected, leaving one common reversal. These
two assignments are physically distinct candidates for this receiver;
their *relative* sign relations agree.

A closed comparison path also supplies a consistency check. The
product of its inferred sign products must equal $+1$, since every
axis sign enters twice.

## Example: an edge axis resolves an axial ambiguity

Take $p_x=(1,0,0)$, $p_y=(0,1,0)$, and $p_e=(1,1,0)$. The axial
comparison is always zero. The other two satisfy

$$
C_{xe}=x_x x_e,\qquad C_{ey}=x_e x_y.
$$

When the edge axis is active, multiplication yields
$C_{xe}C_{ey}=x_x x_y$. Its own sign cancels. If its imbalance is
zero and these are the only three recorded axes, that route for
recovering the relative sign disappears.

## Exhaustive check on the shell

Choose one representative from each opposite pair. For each nonempty
support, count the connected components using the nonzero-dot-product
rule. The support records which trits are nonzero; either sign remains
available on every active axis.

| Components | Supports | Compatible signs per valid comparison record |
|---:|---:|---:|
| 1 | 8,060 | 2 |
| 2 | 127 | 4 |
| 3 | 4 | 8 |

The total is $8,191=2^{13}-1$. More than three components are
impossible: picking one active vector from each component would give
more than three mutually perpendicular nonzero vectors in three
dimensions. One of the four three-component supports is the set of
the three coordinate axes alone.

## Scope

This is a conditional result about a receiver. The geometry supplies
the comparison links; the receiver must still register which way
the active imbalances point relative to one another. The shell axioms
do not establish a physical mechanism for measuring $C_{ij}$.
