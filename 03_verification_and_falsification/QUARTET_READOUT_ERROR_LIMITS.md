# Error limits of the quartet readout

[Minimal edge readout](../01_theory_core/derivations/MINIMAL_EDGE_READOUT.md)  
[Quartet incidence](../01_theory_core/derivations/PROJECTIVE_INCIDENCE_OF_THIRTEEN_AXES.md)

Suppose a shell state has already produced its readings. One or more
stored trits are then replaced by different values. Which changes
can an observer detect using only the relations among the records?
All sums below use balanced ternary arithmetic modulo three.

## A consistency check at every axis

Let $x_i$ be the trit on axis $i$, and let $b_L$ be the recorded sum
for quartet $L$. Add the four quartet readings incident on axis $i$.
The resulting sum contains $x_i$ four times and every other axis
trit once. Thus

$$
\sum_{L\ni i} b_L
= 3x_i+\sum_j x_j
= \sum_j x_j \pmod 3.
$$

Every axis must give the same result. The observer can compare these
13 sums without knowing the original shell state.

## Why one, two, or three changed quartet readings are detectable

Suppose at most three quartet readings change. Their quartets leave
at least one axis untouched: three quartets contain at most twelve
axis occurrences, and the shell has thirteen axes. At that untouched
axis the check sum retains its original value.

Now select one changed quartet. Of its four axes, at most two belong
to the other changed quartets, since two distinct quartets intersect
in exactly one axis. Hence at least one axis receives just the one
selected error. Its check sum changes by a nonzero trit.

The untouched axis and this affected axis now disagree. Therefore no
two valid quartet records can differ in only one, two, or three places.

The bound is attained. Changing one actual shell-axis trit changes
exactly the four quartet sums containing that axis. Both resulting
records are valid. The minimum distance between distinct valid
quartet records is therefore exactly four.

## What the observer can recover

| Stored record and error location | Exact guarantee |
|---|---|
| One changed quartet trit | The original quartet record is uniquely recoverable. |
| Two or three changed quartet trits | The record fails the consistency check. |
| Four changed quartet trits | Some changes produce another valid quartet record. |
| One changed direct edge trit, with all quartet trits correct | The complete record can still describe a valid but different shell state. |

For a single quartet error, try each of the two alternative trit
values at each of the 13 positions and test membership in the set
of valid records. At most one valid record can be one edit away;
two such candidates would differ in at most two places. Under the
single-error assumption, the original record is that unique candidate.

The last row follows from the reconstruction theorem. For each fixed
valid quartet record, every assignment of the six direct edge trits
occurs exactly once among the 729 compatible shell states. An error
in a direct edge trit therefore selects another compatible state.
Recomputing the quartet sums cannot expose it.

## Exhaustive check

Starting with the zero record, add each axis incidence column with
coefficient $-,0,+$, retaining each distinct result. This generates
all 2,187 valid quartet records. Exactly 26 have four nonzero
positions; none have one, two, or three. Since differences of valid
records are valid records, this independently gives minimum distance
four.

These conclusions concern corruption after readout. A genuine change
in the shell can produce a new internally consistent record. Deciding
whether the shell changed requires a comparison across observations
or an independently retained physical signal.
