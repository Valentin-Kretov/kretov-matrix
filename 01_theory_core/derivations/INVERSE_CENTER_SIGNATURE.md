# When a Local Path Count Identifies the Whole Interval

[Center from path multiplicity](./CENTER_FROM_PATH_MULTIPLICITY.md) · [Cell from two events](./CELL_FROM_TWO_EVENTS.md)

Let two distinguishable sources $a$ and $b$ launch simultaneously on the unbounded axial lattice. Each link takes one update. A receiver records the first-arrival time and the number of shortest paths separately for each source. Can one receiver establish that it occupies the center of a ternary cell without reconstructing the boundary?

## Inverse criterion

Assume that the axial distance between the sources is six. A receiver $v$ obtains six shortest paths from each source at update three if and only if $a$ and $b$ differ by two steps along each of the three axes and $v$ is their midpoint.

The source separation is part of the preparation. The receiver needs no coordinates for the individual sources and no prior assignment of the three face pairs.

## Proof

A shortest three-step path has only three possible patterns of absolute coordinate displacement. A shortest path never reverses direction along an axis, so its count is determined by the number of distinct orderings of its steps.

| Absolute displacement, up to axis order | Shortest paths |
|---|---:|
| $(3,0,0)$ | $1$ |
| $(2,1,0)$ | $3!/2!=3$ |
| $(1,1,1)$ | $3!=6$ |

Thus a count of six at update three means that the receiver differs from the source by exactly one step on every axis. If both counts are six, each coordinate of $b-a$ is either zero or has magnitude two. Since the sum of those three magnitudes is six, all three must equal two. On every axis, $v$ is the unique position one step from both endpoints. Hence $v=(a+b)/2$, and the interval has three positions on each axis.

Conversely, when the endpoints differ by two steps on every axis, their midpoint differs from each by one step on every axis. Each source then contributes exactly six shortest paths. This proves both directions and uniqueness of the receiver.

## Exhaustive check

Fix the first source at the origin and enumerate all integer positions of the second source at axial distance six. For each source, propagate integer counts outward for three updates. Sum simultaneous arrivals before forwarding and discard paths that reach a site later than its first arrival. Intersect the two third-arrival layers and inspect the paired counts at every common site.

| Endpoint spans, up to signs and axis order | Positions of second source | Meeting sites per position | Sites with counts $(6,6)$ per position |
|---|---:|---:|---:|
| $(6,0,0)$ | 6 | 1 | 0 |
| $(5,1,0)$ | 24 | 2 | 0 |
| $(4,2,0)$ | 24 | 3 | 0 |
| $(4,1,1)$ | 24 | 4 | 0 |
| $(3,3,0)$ | 12 | 4 | 0 |
| $(3,2,1)$ | 48 | 6 | 0 |
| $(2,2,2)$ | 8 | 7 | 1 |

All 146 source positions are covered. The proof explains why the eight positive cases are related by cubic symmetry.

## Control: the same reading away from the center

Place the sources at $a=(0,0,0)$ and $b=(2,2,0)$. The site $v=(1,1,1)$ lies three steps from each source, with six shortest paths from each. It sees exactly the same local times and counts as the center in the positive experiment.

Here the sources are only four steps apart. Their wavefronts have already met at update two, and $v$ lies outside their shortest-path interval. Thus a receiver's own first arrival from each source differs from the first meeting of the two fronts anywhere in the lattice. The receiver cannot infer that global timing fact from its two counts alone.

## Implication for internal recognition

Under a six-step preparation, one local record identifies both the receiver's role and the geometry of the region to which it belongs. For an implementation inside the Matrix, the unresolved task is specific: how does the receiver obtain an independent record of the source separation? For example, an identified source-to-source arrival time could supply that information under the same equal-delay assumption, provided the protocol retains and communicates it.

This criterion recognizes a geometric center through an internal relation. It does not yet explain how the sources are selected, what physical quantity carries path counts, or how recognition of a local role contributes to self-identification of the whole Matrix.
