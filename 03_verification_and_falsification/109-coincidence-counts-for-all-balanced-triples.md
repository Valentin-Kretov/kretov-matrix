# 109. Minimum coincidence readout for all 44 balanced triples

[Eight-state reconstruction](./108-one-coincidence-recovers-triple-counts.md)

## Observation conditions

Each event activates three distinct directed poles with vector
sum zero. All 44 balanced triples are admissible. Their event
counts are arbitrary nonnegative integers. The labeled frame
is common to all events, and collection is exact.

For every directed pole $v$, measure its total count $m_v$.
An additional coincidence counter records how often two specified
distinct poles are active in the same event. The counters are
chosen in advance. The target is the complete histogram of
triple counts; event order is outside this observation.

## What the 26 individual counts determine

Let $M$ have one row for each of the 26 directed poles and one
column for each of the 44 triples. Entry $M_{vT}$ is one when
$v$ belongs to $T$ and zero otherwise. If $h_T$ counts the events
of type $T$, the measured vector is $m=Mh$.

Every column is balanced. Summing the pole vectors over all
recorded events therefore gives the exact identity

$$
\sum_v m_v v=0.
$$

Its three coordinate equations are independent: the shell contains
the three axial unit vectors. Hence the rank of $M$ is at most 23.
Exact elimination gives rank 23. A square minor of order 23 with
determinant $-3$ certifies the matching lower bound.
Thus coordinate balance accounts for all linear dependencies
among the individual pole counts.

The histogram ambiguity has dimension $44-23=21$.
Knowing the total number of events supplies no further equation:
it already equals $\sum_v m_v/3$.

## Why 21 additional counters are necessary

Each fixed coincidence count adds at most one independent row.
With fewer than 21, the combined matrix has rank below 44.
Its entries are integers, so it has a nonzero rational null vector.
Clear denominators and split the resulting integer vector into
its positive and negative parts. Those parts give two distinct
nonnegative integer histograms with identical records.

The lower bound therefore applies to actual event counts, even
when the total number of events is available.

## A construction attaining the bound

Within a balanced triple, two poles $u,v$ force the third pole
to be $-u-v$. The 44 triples thus contain 132 distinct admissible
unordered pole pairs. Any of the three pairs belonging to a
specified triple measures that triple's frequency directly.

To reproduce one minimum selection:

1. List the 26 nonzero triples of coordinates in lexicographic
   order, using $-1<0<1$ on each axis.
2. Generate unordered three-pole combinations in that list order.
   Keep those with zero vector sum and number them 1 through 44.
3. Install one coincidence counter for each numbered triple below.
   Use the first two poles of that triple in the same list order.

Selected triple numbers:

`11, 19, 20, 21, 22, 23, 26, 27, 28, 29, 31, 32, 34, 35, 36, 37, 39, 40, 42, 43, 44`

These are the nonpivot columns of $M$ under left-to-right exact
elimination. Subtract their measured pole contributions from $m$.
The remaining 23 columns are independent, so the residual pole
totals uniquely determine the other 23 frequencies.

## Verification

With the ordering above, take the pivot columns of $M$ and the
row indices given by the pivot columns of its transpose.
The extracted 23-by-23 minor has determinant $-3$. Appending
the 21 selected coincidence rows to $M$ gives rank 44.

The choice of counters is one reproducible minimum design.
Its numbering carries no physical significance. The result
specifies which event records suffice under the stated preparation;
it does not assign frequencies to the 44 states.
