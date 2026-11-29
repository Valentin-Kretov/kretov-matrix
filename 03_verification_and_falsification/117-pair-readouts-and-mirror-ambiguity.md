# 117. Pair readouts and mirror ambiguity in scaled histories

[Scaled five-event histories](./115-scaling-all-five-event-barrier-records.md) ·
[Single-event rotation-invariant readout](./116-rotation-invariant-readout-for-scaled-histories.md)

## Observation conditions

Take one of the 828 known pole records with two disjoint five-event
histories A and B. At positive integer scale k, its possible
histories are exactly

$$
H_j=(k-j)A+jB,\qquad 0\le j\le k.
$$

The base record and scale are given. Event membership is retained.
An event consists of three directed poles. A pair in this document
consists of two events, with temporal order disregarded.

Classify a pair under a *common* cubic transformation of both
events. Transforming each event independently would erase the
relative orientation being tested. Compare two conventions:
the 24 proper rotations, and all 48 signed coordinate permutations.

## Exact five-event comparison

For each history and each order from one through five, enumerate
subsets of event occurrences of that size, respecting multiplicity.
For each subset, transform all its events together and retain the
lexicographically least representation over the chosen group.
Count these representatives and compare the counts for A and B.

| Group | First distinguished at order 1 | First distinguished at order 2 | Equivalent full histories |
|---|---:|---:|---:|
| Proper rotations | 516 | 312 | 0 |
| Rotations and reflections | 0 | 528 | 300 |

As a cross-check, the 828 unordered pairs of histories fall into
36 orbits under proper rotations. Weighting each representative
by its orbit size recovers all 828 records. Direct transformation
of the full histories confirms every equivalence in the last column.

The cross-classification is also informative. Of the 516 records
distinguished at order one under rotations, 240 remain distinguishable
by pairs when reflections are included, and 276 become equivalent.
Of the remaining 312, the corresponding counts are 288 and 24.

## Why the pair test extends to arbitrary scale

Write $t=j/k$ and $X(t)=(1-t)A+tB$. For any pair-orbit bin,
let $P(U,V)$ count choices of an event occurrence from U and one
from V whose unordered event types lie in that bin. Multiplicities
are retained. This is a symmetric bilinear count.

For $U=V$ it includes self-pairings. It can be reconstructed from
ordinary counts on distinct occurrences: double the unordered
pair counts and add one diagonal self-pairing per occurrence.
The required diagonal totals follow from the single-event orbit
counts. Thus the algebra introduces no additional observation.

For a fixed bin the normalized pair value is

$$
P(X(t),X(t))=P(A,A)+Lt+Qt^2,
$$

where

$$
L=2[P(A,B)-P(A,A)],\qquad
Q=P(A,A)-2P(A,B)+P(B,B).
$$

Two different indices with normalized values $t$ and $s$ agree
in every pair bin only if every bin satisfies

$$
L+Q(t+s)=0.
$$

This is an exact test using integer bin counts. If any single-event
bin differs between A and B, that bin already determines $t$ by
linear interpolation.

For proper rotations, the 312 records with identical single-event
bins have no simultaneous solution for $t+s$ across their pair
bins. Together with the 516 single-event cases, this distinguishes
every $j$ for every positive $k$.

For the full symmetry group, 528 records likewise have no
simultaneous solution. In the other 300, the unique common value
is $t+s=1$. Thus the only remaining ambiguity is $j$ versus $k-j$.
A symmetry exchanges the two base histories in each of these
cases: it maps A to B, preserves their common pole record, and
permutes its two-element set of histories. It therefore exchanges
the scaled mixtures as well. Even a complete history modulo this
group has exactly $\lfloor k/2\rfloor+1$ distinct possibilities.

## Scope

The result uses the full histogram of pair-orbit bins together
with single-event orbit counts. It establishes sufficiency of
observation order two. It does not establish a minimum number
of physical counters. Applying the result to data requires event
membership, a common frame across the paired events, and a stated
convention for reflections. No temporal ordering or transition
probability is inferred.
