# 87. Which pole pairs distinguish a balanced orientation?

[Central position and zero resultant](./86-center-balance-and-impulse-direction.md)

## A readout defined on the existing 13 pairs

Consider a balanced triple $A$ of distinct nonzero ternary
directions. Its three vectors sum to zero. Reversing every direction
gives a different triple $-A$ with the same resultant.

Choose a pole pair $\{v,-v\}$ and fix which end is called positive.
Read $+$ if $v$ belongs to $A$, $-$ if $-v$ belongs to $A$, and
$0$ if neither belongs. These cases exhaust the possibilities:
a balanced triple containing both ends would require its third
vector to be zero.

Reversing the triple reverses every nonzero reading.
Changing the naming convention also exchanges the signs, while
preserving whether the pair can distinguish the two orientations.

## Exact result

Each triple occupies three different pole pairs. Those three
readings distinguish it from its reverse. The other ten give zero
for both orientations. If the candidate triple is unknown, the
complete labeled record also recovers the triple itself: take the
indicated end of each of the three pairs with nonzero readings.

| Type of pole pair | Such pairs | Balanced triples detected by one pair | Reversal pairs distinguished by one pair |
|---|---:|---:|---:|
| Axial | 3 | 16 | 8 |
| Edge | 6 | 10 | 5 |
| Corner | 4 | 6 | 3 |

For a fixed directed pole $v$, write a triple containing it as
$\{v,a,b\}$ with $a+b=-v$. If $v$ has $k$ active coordinates,
each active coordinate gives two ordered choices for $(a_i,b_i)$.
Each zero coordinate gives three. This yields $2^k3^{3-k}$
ordered completions before excluding zero vectors.

Remove $(0,-v)$ and $(-v,0)$, then divide by two to forget order.
The resulting counts for $k=1,2,3$ are respectively 8, 5 and 3.
Each triple containing $v$ is paired with its reverse containing
$-v$, giving the last column directly.

An independent enumeration of all 2,600 unordered three-direction
selections found 44 balanced triples. Testing all 13 pole pairs
on each triple reproduced the table. Counting incidences by
reversal pair gives the check
$3(8)+6(5)+4(3)=66=22(3)$.

## What the optical comparison requires

In the double-slit experiment of Walborn and colleagues, path
marking used polarization. Interference could be recovered in
coincidence measurements conditioned on a polarization outcome
of the partner photon. The experimental variables and recorded
events are specified in the original paper.

The ternary calculation above evaluates different readouts on a
fixed configuration. It supplies exact distinguishability counts.
To explain the optical result, a Matrix model would additionally
need to specify how the marker couples to the paths and predict
detector counts across screen positions, both before and after
conditioning on the partner record. The present counts supply
no fringe profile or physical coupling law.

[Walborn et al., “Double-slit quantum eraser,” Physical Review A 65, 033818 (2002)](https://doi.org/10.1103/PhysRevA.65.033818)
