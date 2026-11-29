# 125. Exact phase transmission on a structured active background

[Reversible phase update](./123-reversible-phase-memory-and-local-recurrence.md) ·
[Confinement on the synchronized background](./124-local-transmission-and-confinement.md)

## Change the preparation, keep the rule

Use the infinite 26-neighbor graph with the same synchronous
two-layer update. A node chooses the most frequent neighboring
phase; at a tie it chooses its own current phase. Denote the
choice by m. All phase arithmetic below is modulo three.

$$
\phi_x(t+1)=m_x(t)+\phi_x(t)-\phi_x(t-1).
$$

Use the graph labels to specify a preparation

$$
b_x(t)=t+g\cdot x \pmod 3,
$$

where the three entries of g are balanced trits and g is nonzero.
The dot product here specifies a sum of phase increments under
graph translations. It requires no physical length or angle.

Among all 27 local offsets including the center, the map
$v\mapsto g\cdot v$ takes each phase value nine times: varying
one coordinate with nonzero coefficient cycles through all three
values. Removing the center leaves 8 neighbors at offset zero
and 9 at each other phase offset. The tie rule selects the node's
current phase. Substitution in the update gives exactly $b_x(t+1)$.
Thus the preparation is an evolving solution at every site.

## A single-site test and its causal boundary

At time zero shift the origin by $s=+1$ or $-1$. Keep the previous
layer and every other site on the reference background. Measure
the difference between the perturbed and reference runs.

Choose any corner displacement $v=(\pm1,\pm1,\pm1)$. At time
$n$, the site $nv$ has exactly one neighbor that could already
carry a disturbance at time $n-1$: the site $(n-1)v$.
Reaching each of the three extremal indices in $n$ steps requires
advancing all three indices with the prescribed signs at every
step. The two local memory layers at the receiving site are still
unperturbed immediately before this first possible arrival.

Let $a=-g\cdot v$ be the predecessor's background phase relative
to the receiving node. If the predecessor carries a shift $s$,
direct counting gives the first-arrival rule:

| Condition | Relative change in the receiving node |
|---|---|
| $a=0$ | $s$ |
| $a\ne0$ and $s=a$ | $-a$ |
| $a\ne0$ and $s=-a$ | $0$ |

In the last case one count moves from a nine-count phase to the
eight-count phase. The resulting maximum is tied, so the receiver
retains its own phase as selector. A zero incoming change also
produces zero outgoing change at this boundary.

## Which fastest routes persist?

The relative phase offset a is constant along the chosen chain.
If $g\cdot v=0$ modulo three, the first row of the rule repeats.
For every positive integer $n$ the deviation at site $nv$ and
time $n$ is exactly $s$. Locality excludes an earlier arrival.

If $g\cdot v\ne0$, the leading shift either vanishes immediately
or changes to $-a$ and vanishes at the second receiver. This
statement concerns the earliest corner arrival. Later arrivals
and other paths are separate questions.

| Nonzero entries of g | Backgrounds | Persistent corner directions per background |
|---:|---:|---:|
| 1 | 6 | 0 |
| 2 | 12 | 4 |
| 3 | 8 | 2 |

The eight corner directions in the table are directed. Opposite
directions are counted separately.

## Independent check and scope

A periodic 9-by-9-by-9 simulation updated all 729 nodes from
their actual 26-neighbor phase histograms and stored previous
layers. For all 26 backgrounds and both initial shifts, the
eight predicted corner readings were checked after each of four
updates. All 1,664 readings agreed. The period nine accommodates
the phase pattern, and no periodic copy can reach the tested
sites earlier within this time window.

The infinite-distance result follows from the unique-predecessor
proof. It gives an operational arrival time in updates along the
specified chains. It does not yet give the transverse profile,
wake, isotropy, or an internal realization of the update clock.
