# 75. Local position from three unlabeled face trits

[Four-face geometry](./FOUR_FACE_FOCUS_READOUT.md) ·
[Center at each scale](./74-center-at-each-ternary-scale.md)

Fix the reference tetrahedron and one scale of the ternary cell.
Take one low trit from each of any three distinct faces. Discard the
face labels and the order of the readings. What survives is enough
to identify the geometric class of the local position.

## Recovering the missing value

Let $B(x)$ be the balanced residue of $x$ modulo three.
Each reading is $\ell_v=B(1+v\cdot d)$, where
$d\in\{-1,0,+1\}^3$ is the local address.

The four exact face readings sum to $4$. Their low trits therefore
sum to $1$ modulo three. Given the three observed values $a,b,c$,
the missing trit is uniquely determined:

$$
u=B(1-a-b-c).
$$

The sum is independent of order. Appending $u$ recovers the counts
of minus, zero and plus trits across the four faces. This calculation
requires no assignment of a value to a named face.

## Reading the position class

Here $n_-$, $n_0$ and $n_+$ count the three trit values in the
completed four-face record. The rows refer to the fixed tetrahedron
with vertices $(+,+,+)$, $(+,-,-)$, $(-,+,-)$ and $(-,-,+)$.

| Local position | Sites | $n_-$ | $n_0$ | $n_+$ |
|---|---:|---:|---:|---:|
| Center | 1 | 0 | 0 | 4 |
| Axial site (cube face center) | 6 | 2 | 2 | 0 |
| Cube edge midpoint | 12 | 1 | 1 | 2 |
| Vertex of the reference tetrahedron | 4 | 0 | 3 | 1 |
| Opposite of a reference vertex | 4 | 3 | 0 | 1 |

To derive the table, reduce the exact readings from the four-face
geometry modulo three. For example, at an edge midpoint the exact
values are $3,1,1,-1$ in some order. Their balanced residues are
$0,+1,+1,-1$, giving the count triple $(1,1,2)$.
All five rows have distinct count triples. Together they account
for the center and all $6+12+4+4=26$ shell sites.

An example shows what label loss preserves. Suppose the three
observed trits are $-,0,+$. Their sum is zero, so the missing
trit is $+$. The completed counts identify an edge midpoint.
All twelve edge midpoints have those counts.

## Why three readings are necessary in general

At the center, any two faces give $(+,+)$. At an edge midpoint,
two of the four faces also give $(+,+)$. The same pair of observed
values is therefore compatible with two different position classes.
Combined with the reconstruction above, this proves that three is
the minimum number sufficient for every local site when labels
are unavailable.

## Finite check and scope

For each of the 27 local addresses, omit each face in turn,
discard the labels, and reconstruct the missing trit. In all
$27\times4=108$ cases, the completed counts matched the counts
computed directly from all four faces.

The result applies at any one scale for which the local face trits
are available. Recovering a parent reading from fine-scale data
is a separate operation. The two vertex classes are defined
relative to the chosen tetrahedron and exchange roles if that
reference is inverted. Assigning physical constants to individual
sites would require information beyond these counts.
