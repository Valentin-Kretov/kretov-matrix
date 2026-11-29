# 90. Recovering a balanced triple with one missing or wrong trit

[Fixed pole-pair selections](./88-minimum-pole-pairs-for-balanced-triples.md) ·
[Adaptive readings](./89-adaptive-pole-pair-reconstruction.md)

## Observation conditions

One of the 44 balanced triples remains fixed. Choose a labeled set
of pole pairs before taking any readings and read each pair once.
Each valid reading is minus, zero or plus. A zero records that the
triple occupies neither end of the pair. For a missing reading,
only the identity of the unread pair is available.

| Recovery requirement | Minimum fixed selection | Successful selections at that size |
|---|---:|---:|
| Exact readings | 7 pairs | 4 |
| One known missing position | 11 pairs | 12 |
| One arbitrary wrong trit at an unknown position | 13 pairs | 1 |

## Why the three thresholds differ

For a fixed selection, define the distance between two records as
the number of labeled positions at which their trits differ.
Let $d$ be the smallest such distance over distinct triples.

Exact identification requires $d\geq1$. Recovery after one known
omission requires $d\geq2$: removing any one position then leaves
at least one distinction between every pair of triples.

Correction of one unknown substitution requires $d\geq3$.
At this distance, changing one trit cannot bring the observed
record within one change of a second valid record. Conversely,
two records at distance two admit a common observation: take
one differing position from each record. That observation is
one substitution away from either source.

## Exhaustive check over all fixed selections

Generate the 44 triples and their signed records on all 13 pairs.
For each of the 8,192 selections of pairs, restrict the records
to that selection and compute the minimum over all 946 comparisons.

| Pairs selected | Exact recovery | Recover one omission | Correct one substitution |
|---|---:|---:|---:|
| 0–6 | 0 | 0 | 0 |
| 7 | 4 | 0 | 0 |
| 8 | 24 | 0 | 0 |
| 9 | 275 | 0 | 0 |
| 10 | 246 | 0 | 0 |
| 11 | 78 | 12 | 0 |
| 12 | 13 | 13 | 0 |
| 13 | 1 | 1 | 1 |

Entries count successful selections. One working 11-pair selection
uses every pair except those through $(1,0,-1)$ and $(1,1,1)$.

## Full record and decoding check

Across all 13 readings, the numbers of unordered record pairs at
distances 3, 4, 5 and 6 are respectively 58, 276, 276 and 336.
They sum to 946. Thus the full record also tolerates any two
known omissions. Some three-position omissions erase all
distinctions between a pair of triples.

For a direct substitution check, take each of the 44 full records.
Keep it once unchanged and replace each of its 13 trits in turn
by each of the two other signs or zero, as applicable. The
resulting set contains exactly $44(1+13\cdot2)=1188$ distinct
observations. Each has a unique source triple. To recover it,
select the valid record agreeing in at least 12 of the 13 positions.

The guarantee concerns errors in reading a stable configuration.
A change of the triple during observation requires a rule for
how the state evolves between readings.
