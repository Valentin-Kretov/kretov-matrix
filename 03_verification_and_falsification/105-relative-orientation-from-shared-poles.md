# 105. Relative orientation from shared poles

[Orientation of an individual equal-edge triple](./104-inversion-and-cubic-rotation-of-balanced-triples.md)

## Which relation survives a change of frame?

Let $A$ and $B$ be balanced triples of edge vectors in the same
cubic cell. There are eight such triples. The individual sign
$\chi(A)$ from step 104 changes under reflection. The product

$$
\rho(A,B)=\chi(A)\chi(B)
$$

is unchanged under a common rotation or reflection, since the
two determinant factors multiply to one. The value $+1$ means
that the triples belong to the same proper-rotation orbit;
$-1$ means that they belong to opposite orbits.

The following construction obtains the same answer directly
from labeled poles. The two records must refer to the same cell
or have a known correspondence between their pole pairs.

## Count shared and opposite poles

Write $-B=\{-v:v\in B\}$ and count

$$
s=|A\cap B|,\qquad o=|A\cap(-B)|.
$$

| Shared poles $s$ | Opposite poles $o$ | Relative sign $\rho$ | Ordered pairs |
|---:|---:|---:|---:|
| 3 | 0 | +1 | 8 |
| 1 | 0 | −1 | 24 |
| 0 | 1 | +1 | 24 |
| 0 | 3 | −1 | 8 |

For distinct triples other than full inverses, exactly one
unoriented pole pair is occupied by both. At that pair, the
same end indicates opposite orientation signs. Opposite ends
indicate equal orientation signs.

## Derivation

Within each triple, label the three edge vectors by their zero
coordinate. Each coordinate column then contains a zero in a
fixed row and two opposite signs in the other rows. The column
of $B$ either agrees with the corresponding column of $A$ or
has both signs reversed. All three column choices are independent:
each preserves balance and the zero pattern.

Let $k$ be the number of reversed columns. The formula for
$\chi$ uses one nonzero entry from each column, giving
$\rho=(-1)^k$.

Each edge vector uses exactly two columns. Its pole is shared
when both columns agree, opposite when both are reversed, and
on a different pole pair when exactly one is reversed. Hence

$$
s=\binom{3-k}{2},\qquad o=\binom{k}{2},
$$

where a count is zero if fewer than two columns are available.
For fixed $A$, exactly $\binom{3}{k}$ triples $B$ reverse $k$
columns. Taking $k=0,1,2,3$ gives the four rows of the table,
with multiplicities $8,24,24,8$ over all choices of $A$.

## Exhaustive check and scope

Enumerate the eight balanced triples from the twelve edge poles.
For all 64 ordered pairs, compute $s$, $o$ and $\chi(A)\chi(B)$
independently. Applying each of the 48 signed coordinate
permutations to both triples preserves all three results in
every case.

This gives an exact comparison between two accessible records.
If the records describe successive states, the calculation
requires a retained trace of the earlier state or of its relevant
pole relations. It supplies neither a retention mechanism nor
a preference for one orientation.
