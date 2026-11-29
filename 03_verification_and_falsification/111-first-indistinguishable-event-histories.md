# 111. The first indistinguishable event histories

[Rank of the pole readout](./109-coincidence-counts-for-all-balanced-triples.md) ·
[Realizable records for small batches](./110-when-balanced-pole-totals-are-impossible.md)

## A change of event membership invisible to every pole counter

An event is an unordered triple of distinct nonzero ternary poles
with zero vector sum. A history here is a histogram of the 44
event types. The observation is the vector of 26 pole totals.
Temporal permutations are already identified before comparison.

| Column 1 | Column 2 | Column 3 |
|---|---|---|
| $(-1,-1,-1)$ | $(1,1,0)$ | $(0,0,1)$ |
| $(0,1,0)$ | $(-1,-1,1)$ | $(1,0,-1)$ |
| $(1,0,1)$ | $(0,0,-1)$ | $(-1,0,0)$ |

Every row and every column sums to zero. Reading the rows gives
one history of three events. Reading the columns gives another.
Each of the nine poles occurs once in both histories. A coincidence
counter on the first two entries of the top row reads one for
the row history and zero for the column history.

## Exhaustive small-batch audit

Enumerate multisets of event types with repetition allowed.
For each multiset, concatenate its pole labels and sort the result.
This key retains the exact totals and discards event membership.
Group histories by key.

| Events | Histories | Distinct keys | Keys with two histories |
|---:|---:|---:|---:|
| 1 | 44 | 44 | 0 |
| 2 | 990 | 990 | 0 |
| 3 | 15,180 | 15,132 | 48 |
| 4 | 178,365 | 176,000 | 2,365 |

No key in these four batch sizes has more than two histories.
For every size-three collision, the nine poles are distinct.
Each event of one history shares exactly one pole with each
event of the other. Placing those intersections in a table gives
the row–column construction for every one of the 48 collisions.

## Relation to the rank deficit

Let $M$ be the pole-by-event incidence matrix. For each of the 48
collisions form the signed histogram difference $h_1-h_2$.
Each difference belongs to the kernel of $M$, since both histories
have the same pole totals. Exact elimination on the resulting
48-by-44 matrix gives rank 21.

The incidence matrix has rank 23 and 44 columns. Consequently
these three-event differences span its entire 21-dimensional
kernel over the rationals. This statement concerns linear
combinations; realizable histories have nonnegative integer counts.

## A distinction that first appears at four events

Of the 2,365 four-event collisions, 2,112 have an event in common.
Removing it leaves a three-event collision. The remaining 253
have disjoint event-type supports.

A three-event replacement in a four-event history leaves at least
one event unchanged. It therefore cannot directly connect either
member of a disjoint pair to the other. Nor can it connect them
through a third history: exhaustive enumeration found exactly
two histories for each such key. Thus three-event replacements
span all invisible linear directions but do not connect every
pair of realizable histories at fixed totals.

This is a property of the event readout. Interpreting either
history as a physical process requires a preparation and a
measurement that preserve the specified coincidence relations.
