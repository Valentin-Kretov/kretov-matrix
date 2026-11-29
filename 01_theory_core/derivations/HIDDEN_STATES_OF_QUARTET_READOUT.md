# Hidden states of the one-trit quartet readout

[Quartet sums and ternary carry](./QUARTET_READOUT_AND_TERNARY_CARRY.md)  
[Incidence of the thirteen axes](./PROJECTIVE_INCIDENCE_OF_THIRTEEN_AXES.md)

Each axis carries one balanced trit. Each quartet reports only the
lowest trit of its sum. How many shell configurations can the receiver
distinguish, and which changes remain invisible?

## The readout

Let $A$ be the integer incidence matrix: rows are quartets, columns
are axes, and $A_{Li}=1$ exactly when axis $i$ belongs to quartet $L$.
For a shell configuration $x$, the recorded trits are

$$
y=Ax\pmod 3.
$$

Balanced representatives $-1,0,+1$ give the three residues. Thus the
calculation keeps every possible axis input. The loss occurs when the
receiver discards the carry from a quartet sum.

## Why exactly seven independent trits survive

Write $r$ for the rank of $A$ over $\mathbb F_3$. Every quartet
contains four axes, and any two distinct quartets meet once. Over
the integers this gives

$$
AA^\mathsf{T}=3I+J,
$$

where $J$ is the $13$ by $13$ all-ones matrix.

**Upper bound.** The difference of any two rows has zero dot product
modulo three with every row: the relevant intersection counts are
either one or four, which have the same residue. Fix one reference
row. The differences from it span a space of dimension at least
$r-1$, since adding the reference row recovers the full row span.
All these differences lie in the kernel, whose dimension is $13-r$.
Thus $r-1\leq13-r$, giving $r\leq7$.

**Lower bound.** Over the reals, $3I+J$ has eigenvalue 16 along the
all-ones vector and eigenvalue 3 in the twelve directions of zero
sum. Hence

$$
|\det A|=4\cdot3^6.
$$

Elimination modulo three can be carried out using integer row swaps,
sign changes, and additions of row multiples. After elimination,
$13-r$ rows have every entry divisible by three. Factoring a three
from each such row shows that $3^{13-r}$ divides the determinant.
Its exact power of three is six, so $r\geq7$.

Together the bounds give rank seven and kernel dimension six.
Direct elimination of the incidence table gives the same ranks:
seven for the readout and six for the quartet differences.

## Count and interpretation

| Quantity | Exact count |
|---|---:|
| Shell configurations | $3^{13}=1,594,323$ |
| Distinct attainable readout records | $3^7=2,187$ |
| Configurations per attainable record | $3^6=729$ |
| Nonzero configurations giving the all-zero record | $728$ |

If $x_0$ gives a particular record, all configurations giving that
record are exactly $x_0+h$, with $Ah=0$ modulo three. This proves
that every attainable record has the same ambiguity.

The row differences already span at least six dimensions, and the
entire kernel has exactly six. Therefore every invisible change is
a sum, modulo three, of differences between quartet indicators.
The two-quartet example from the previous derivation generates a
whole class of changes; combinations of that kind exhaust the loss.

These are equivalences of observations. A sequence of modular
additions used to describe an equivalence supplies no physical route
between the corresponding configurations.

## Which zero is being counted?

The 729 configurations here share thirteen zero **residues**. The
5,883 configurations in the earlier balance test have zero **vector
resultant**. These are different conditions on the same input space.
Neither count can be substituted for the other.

For this receiver, exact identification of an unrestricted input
requires additional information that distinguishes all 729 members
of its class. Six further trits are the counting minimum, since
five trits distinguish at most 243 cases. Whether the Matrix carries
that information in spatial relations, temporal memory, or another
observable remains open.
