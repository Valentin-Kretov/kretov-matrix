# A Local Center Test from Arrival Links

[Inverse center signature](./INVERSE_CENTER_SIGNATURE.md) · [Center from path multiplicity](./CENTER_FROM_PATH_MULTIPLICITY.md)

Two sources can each send six shortest paths to the same receiver in three axial steps even when the receiver lies outside their shortest-path interval. The aggregate counts lose one piece of information: whether the two sets of paths enter through any of the same neighboring sites. Keeping that information makes the center test local.

## Preparation and observable

Use the unbounded axial lattice with one update per link. Two distinct tagged sources launch simultaneously. At receiver $v$, retain the first-arrival update, the shortest-path count, and the incoming link for each contribution. Assume both first arrivals occur at update three and each source contributes six paths.

Let $P_a$ and $P_b$ be the sets of incoming links used by the respective sources. A link is identified by its neighbor at the receiver. Define the observed overlap

$$
m=|P_a\cap P_b|.
$$

The receiver can calculate this number by matching local link identities across the two tagged records.

## Derivation

Set the receiver at the origin for the proof. Six shortest paths in three steps require one step along each axis: the six routes are the six orders of those steps. The source therefore has coordinates $(\pm1,\pm1,\pm1)$ relative to the receiver.

For each axis, exactly two of the six orders take that axis last. Thus each source reaches the receiver through exactly three links, with two paths on each link. On a given axis, the incoming neighbor is on the same side of the receiver as the source.

Two sources use the same incoming link on precisely those axes where their coordinate signs agree. On each such axis their separation is zero. On each of the remaining $3-m$ axes their separation is two. Their axial distance is therefore

$$
d(a,b)=2(3-m).
$$

If $m=0$, the sources occupy opposite corners relative to the receiver. Their shortest-path interval is a $3\times3\times3$ cell with the receiver at its unique geometric center. Conversely, opposite corners use disjoint incoming links at that center. Under the stated preparation, disjointness is both necessary and sufficient.

## Exhaustive check

Fix the receiver and place each source successively at every site of axial distance three. There are 38 possible sites and 703 unordered pairs of distinct sites. For each source, propagate shortest-path counts for three updates and retain the last link used to reach the receiver. Of the 703 pairs, 28 produce the aggregate signature $(6,6)$.

| Shared incoming links $m$ | Recovered source distance | Pairs with this record | Receiver position |
|---:|---:|---:|---|
| 0 | 6 | 4 | Center of the cubic interval |
| 1 | 4 | 12 | Outside the interval along one axis |
| 2 | 2 | 12 | Outside the interval along two axes |

These counts have an independent geometric check. The eight possible corner sources form 12 cube edges, 12 face diagonals, and 4 body diagonals. Only the body diagonals pass through the receiver.

## What changed in the recognition problem

The previous test supplied source separation as part of the preparation. The local link record now recovers it. For example, a false candidate with source distance four still reads six paths from each source, but one incoming neighbor contributes to both records. That shared link resolves the ambiguity at the receiver itself.

The timing and transport assumptions remain explicit. An implementation needs identifiable launches, equal axial delays, and a response that preserves incoming-link identity when several shortest paths arrive together. The result supplies a concrete candidate for an internal observation of centrality. How the Matrix forms the source pair, stores the record, and uses the recognized relation in its subsequent state remains a dynamical question.
