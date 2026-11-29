# Recovering the focus from any three face trits

[Four-face geometric readout](./FOUR_FACE_FOCUS_READOUT.md)

Fix the four labeled tetrahedral faces of the preceding construction.
Let each face report only the lowest balanced trit of its signed
reading. How much of the focus position survives this reduction?

## Exact recovery within one ternary cell

Write $v$ for the vertex opposite a face and $p$ for the focus.
Let $r_v$ be the balanced residue of its face reading:

$$
r_v \equiv 1+v\cdot p \pmod 3,\qquad r_v\in\{-1,0,+1\}.
$$

The full readings sum to four, so their residues satisfy

$$
r_A+r_B+r_C+r_D\equiv 1\pmod 3.
$$

Any three labeled readings therefore determine the missing one.
The full-value reconstruction from the preceding step also gives
an integer identity before division:

$$
\sum_v (1+v\cdot p)v=4p.
$$

Reducing both sides modulo three and using $4\equiv1$ gives

$$
p\equiv\sum_v r_v v\pmod 3.
$$

Each coordinate of the focus already belongs to $\{-1,0,+1\}$.
Its residue therefore identifies its exact coordinate within this
cell. Taken together, these two identities reconstruct the focus
from any three labeled face trits.

At the center all four readings are $+1$. Conversely, if any three
are $+1$, the missing residue is also $+1$. The reconstructed
position is zero because the four reference vertices sum to zero.

## Worked example

At $p=(1,0,0)$ the full readings in face order $A,B,C,D$ are
$(2,2,0,0)$. Their lowest balanced trits are $(-1,-1,0,0)$.
If the reading on $B$ is missing, the three others imply

$$
r_B\equiv 1-r_A-r_C-r_D=2\equiv-1\pmod 3.
$$

The position follows from $-A-B=(-2,0,0)\equiv(1,0,0)$.
The negative trits in this example encode a residue; both original
nonzero signed distances were positive.

## Minimality and the role of the fourth face

Two trits admit only nine records. Three admit 27, and every choice
of three faces distinguishes all 27 sites. Thus three trits are the
exact minimum for an unrestricted focus position in this fixed cell.

| Available record | What it determines |
|---|---|
| Any three correct trits, with face identities | The exact site and the missing trit |
| All four trits, one of them changed | The sum check detects the error |
| All four trits, one changed at an unknown face | The correct site is generally ambiguous |

Indeed, all 27 four-trit records satisfying the sum check occur.
If the check fails after one substitution, adjusting any one of the
four positions to restore the sum produces a valid record. The check
alone cannot identify the damaged face.

## Scope

The reconstruction requires the same labeled tetrahedral reference
throughout. For a focus free to range over the infinite lattice,
positions differing by three axial steps have identical residues.
The result identifies position within the specified cell.

This also distinguishes two earlier readouts. For the 13 quartet
sums of axis imbalances, discarding the carry hides 729 states per
record. For the tetrahedral face readings of a single focus, three
lowest trits retain its full local position. The difference follows
from the respective observation laws and their domains.
