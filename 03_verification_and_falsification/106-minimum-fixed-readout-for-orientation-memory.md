# 106. Minimum fixed readout for retaining orientation

[Relative orientation from shared poles](./105-relative-orientation-from-shared-poles.md)

## Observation conditions

An earlier state A and a later state B are each one of the eight
balanced equal-edge triples. The later state is fully available.
Before A becomes inaccessible, read a fixed selection of labeled
opposite pole pairs. Each reading is minus, zero or plus.

The task is to recover the relative orientation for every A and B.
The two records use the same cubic frame and pole labels.

## Why the earlier orientation is exactly the required information

Step 105 gives the relative orientation as

$$
\rho(A,B)=\chi(A)\chi(B).
$$

If the earlier record fixes the sign of A, it suffices for every B.
Conversely, if two earlier states of opposite sign share a record,
choose the same later B for both. Their required answers differ
despite identical available data. Thus separating the two earlier
orientation classes is necessary and sufficient.

## Exhaustive fixed-readout test

Only the six edge pairs can report a nonzero value on these
eight triples. For each subset of the six pairs, form the signed
record of each triple. Group triples with identical records.
A selection succeeds exactly when every occupied group has a
single orientation sign.

| Edge pairs read | Selections tested | Successful selections |
|---:|---:|---:|
| 0 | 1 | 0 |
| 1 | 6 | 0 |
| 2 | 15 | 0 |
| 3 | 20 | 16 |
| 4 | 15 | 15 |
| 5 | 6 | 6 |
| 6 | 1 | 1 |

The enumeration covers all 64 selections and all eight states.
One minimum selection uses the pairs represented by
$(0,1,-1)$, $(0,1,1)$ and $(1,-1,0)$.

The first two readings in this example identify the signed vector
whose first coordinate is zero: exactly one of those pairs is
occupied. Balance then fixes the other nonzero entries in its
two active coordinate columns. Two completions remain, differing
in the sign of the first column. In one completion the third pair
is occupied; in the other it is empty. Its reading resolves the
choice. The exhaustive test establishes that no two fixed pair
readings suffice for the orientation task.

## Acquisition and retention

Three suitable fixed readings suffice to acquire the sign.
After decoding, one signed trit with occupied values minus and
plus suffices to retain it in a common frame. Both orientation
classes occur, so a record with only one possible value cannot
succeed. A common reflection changes both individual signs and
preserves their product.

The result assumes access to labeled pair readings at acquisition.
It specifies how much information suffices and leaves open which
physical center–pole relation, if any, retains it through a change
of state.
