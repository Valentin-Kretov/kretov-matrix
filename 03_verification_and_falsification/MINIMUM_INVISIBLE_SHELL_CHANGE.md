# The smallest invisible difference between shell states

[Hidden quartet states](../01_theory_core/derivations/HIDDEN_STATES_OF_QUARTET_READOUT.md)  
[Readout error limits](./QUARTET_READOUT_ERROR_LIMITS.md)

Compare two ternary shell states at the same 13 identified axes.
Write $h_i$ for the difference of their trits modulo three.
Its support is the set of axes where the states disagree.
The difference is invisible to the quartet receiver precisely when

$$
\sum_{i\in L}h_i=0\pmod 3
$$

for every quartet $L$. We seek the smallest nonempty support.

## Why fewer than six changed axes cannot be invisible

Choose a changed axis $p$. Each of its four quartets must contain
another changed axis. Otherwise that quartet reads $h_p$, which is
nonzero. The four quartets share only $p$, so at least four other
axes must change. This already excludes supports of sizes one to four.

Suppose exactly five axes change. Each quartet through $p$ then
contains exactly one of the other four. Its trit must be $-h_p$
to cancel the reading. The same reasoning applies at every changed
axis: each would require all four others to have its opposite sign.
This is impossible even for three mutually compared nonzero trits.
Hence every nonzero invisible difference has support at least six.

## What equality requires

Suppose exactly six axes change. Viewed from any changed axis $p$,
the other five are distributed among its four quartets. Every quartet
must receive at least one, so the counts are $2,1,1,1$.

In the three quartets with a single partner, the partner has sign
$-h_p$. In the remaining quartet both partners must have sign $h_p$:
three equal nonzero trits sum to zero modulo three. Thus precisely
three changed axes have each sign, and the three of either sign lie
together in a quartet.

Call these two quartets $A$ and $B$. They are distinct and intersect
in one axis. Their intersection is unchanged: each quartet has only
its own three changed axes. Consequently every minimal difference
has the form

$$
h=\mathbf 1_A-\mathbf 1_B.
$$

Conversely, every such difference is invisible. Its exact sums on
$A$ and $B$ are $+3$ and $-3$; all other quartet sums are zero.
All thirteen lowest trits therefore vanish.

The positive triple determines $A$ uniquely, and the negative triple
determines $B$. There are $13\cdot12=156$ ordered choices of distinct
quartets, hence exactly 156 minimal invisible differences.

## Exhaustive check

Using one reference quartet, form its differences with the other
quartets and enumerate their ternary span. These differences generate
the full kernel of the readout. Grouping the 729 distinct results by
the number of changed axes gives:

| Axes changed | Invisible differences |
|---:|---:|
| 0 | 1 |
| 6 | 156 |
| 9 | 494 |
| 12 | 78 |
| **Total** | **729** |

The counts refer to distinct difference patterns from any fixed
initial state. They assign no probability or transition rate to
those patterns.

## Scope for the observer

If two successive shell states differ on at most five axes, a receiver
that retains all thirteen quartet trits can establish whether any
change occurred. It need only compare its old and new records.
Locating every changed axis is a separate inference.

For a six-axis difference, the theorem identifies the precise
exception: a positive quartet triple paired with a negative one.
Retaining the carries of those two quartets distinguishes the states.
This is a comparison between complete configurations. It does not
require the six axes to switch in one physical event.
