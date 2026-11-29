# 116. One rotation-invariant event counter across 828 records

[Orientation under cubic rotations](./104-inversion-and-cubic-rotation-of-balanced-triples.md) ·
[All histories of each scaled record](./115-scaling-all-five-event-barrier-records.md)

## Can the same readout distinguish different histories?

For each of the 828 five-event barrier records, let A and B be
its two histories. At scale k every compatible history has the form

$$
H_j=(k-j)A+jB,\qquad 0\le j\le k.
$$

A selected pole coincidence can distinguish these histories when
the selection is tailored to the record. Here we fix one observable
before inspecting any record: $F(H)$ counts positive-orientation
equal-edge triples in history $H$. The same counter applies to
every record. It requires event membership and a common handedness
convention. Rotating the cubic axes does not change it.

## What the individual pole totals already fix

Let $x,y,z$ count events of squared-length types $(1,1,2)$,
$(1,2,3)$ and $(2,2,2)$ respectively. Let $L_1,L_2,L_3$ be
the observed totals on axial, edge and corner poles. Counting
the members of each event gives

$$
L_1=2x+y,\qquad L_2=x+y+3z,\qquad L_3=y.
$$

These equations determine $x,y,z$ from the pole record.
In particular, A and B have the same equal-edge total $z$.
What can differ is the division of that total between the two
orientation classes. Reversing the handedness convention replaces
$F$ by $z-F$; the absolute difference between A and B is unchanged.

## Exhaustive result

Regenerate the five-event histograms as in step 113 and retain
the 828 records with two disjoint histories. In each equal-edge
event, label its vectors by their zero coordinates and evaluate
the orientation sign of step 104. Sum the positive events in
each history, counting repetitions.

| Absolute difference in F between A and B | Records |
|---:|---:|
| 0 | 312 |
| 1 | 348 |
| 2 | 144 |
| 3 | 24 |

Since the counter is additive,

$$
F(H_j)=kF(A)+j\,[F(B)-F(A)].
$$

For 516 records the coefficient of $j$ is nonzero, so one exact
counter reading identifies the history at every positive integer
scale. For 312 records the counter is constant throughout.

## Why the 312 failures extend to a class of readouts

Under proper cubic rotations the 44 event types form four orbits:
one of type $(1,1,2)$, one of type $(1,2,3)$ and two of type
$(2,2,2)$. An additive readout assigning the same contribution
to rotated copies of an event depends only on the four orbit
counts. Those counts are $x,y,F,z-F$.

For the 312 records with equal $F$, all four counts agree.
Every additive readout of this rotation-invariant kind must
therefore agree on A and B, and on all their scaled mixtures.
The result leaves open readouts using labeled pole coincidences
or relations between different events.

The enumeration concerns exact matrix records. A physical test
requires an independently specified event preparation, a way
to register event membership and an operational orientation
reference. No event rates or physical coupling values enter
the calculation.
