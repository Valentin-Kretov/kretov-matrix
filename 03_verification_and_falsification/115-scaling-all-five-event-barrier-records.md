# 115. Scaling all 828 five-event barrier records

[Five-event classification](./113-five-event-replacements-are-necessary.md) ·
[First scaling example](./114-scaling-the-five-event-record.md)

## Result

Let m be any of the 828 five-event pole records with exactly two
histories A and B whose event-type supports are disjoint.
For every positive integer k, the complete set of histories of km is

$$
H_j=(k-j)A+jB,\qquad j=0,\ldots,k.
$$

Here A and B are event-count vectors. A coefficient multiplies
the full histogram, including any repeated event type.

## Direct check at scale two

Generate the five-event records as in step 113 and retain the
828 specified records. Double each pole count. Enumerate histories
by choosing an occupied pole, branching over admissible events
containing it, and subtracting their three pole contributions.
Discard branches that would produce a negative residual. To avoid
counting orderings, exclude earlier alternatives for that pole
from subsequent branches after each alternative is processed.

Every doubled record had exactly three histories: 2A, A+B and 2B.
The following independent check establishes the result at all scales.

## Exact test for additional feasible directions

For each record discard event types touching a zero-count pole.
Let M be the pole incidence matrix restricted to the remaining
event types and occupied poles. The vector $d=B-A$ lies in its
kernel. At the midpoint $(A+B)/2$, every type used by either
history has positive count; the other types still have zero count.

Choose a type $i$ occurring in A. Since the supports are disjoint,
$d_i\ne0$. Subtracting a suitable multiple of $d$ from any kernel
vector makes its $i$-th entry zero. This subtraction leaves entries
outside the union of the two supports unchanged.

It therefore suffices to test the reduced kernel

$$
Mz=0,\qquad z_i=0,\qquad
z_t\ge0\ \text{for every type }t\text{ absent from both A and B}.
$$

Any feasible history outside the line through A and B would yield
a nonzero solution of this test by subtracting the midpoint and
then removing the component along d.

| Dimension of kernel of M | Records | Nonzero solutions of the reduced test |
|---:|---:|---:|
| 1 | 528 | None |
| 2 | 288 | None |
| 3 | 12 | None |

For reproducibility, compute a rational basis after deleting
column $i$. The remaining test has dimension zero, one or two.
In one dimension check both signs. In two dimensions each
outside-support entry gives a homogeneous half-plane inequality.
Test both rays of every nonzero boundary line and the coordinate
rays. Any nonzero intersection contains a boundary ray unless
the whole plane is allowed. All tests used exact arithmetic.

## Why the line gives precisely k+1 integer histories

Nonnegativity and disjoint supports restrict the feasible line
for m to the segment from A to B. Scaling by k gives the segment
from kA to kB.

The integer vector $d=B-A$ is primitive. Otherwise, dividing it
by the common divisor of its entries would give a third integer
history strictly between A and B, contrary to their enumeration.
The integer points on the scaled segment are therefore exactly
the displayed $H_j$.

Each advance in j removes five events of A and inserts five of B.
The supports are disjoint, so advancing by more than one cannot
reduce the replacement size. Five-event replacements connect
the entire segment; smaller replacements leave every history
isolated at the same pole totals.

## One coincidence resolves the scaled record

Choose a type $t$ occurring in A and count coincidences on any
two of its three poles. Their third pole is fixed by zero vector
sum, so the coincidence count equals $h_t$. Along the segment,

$$
h_t=(k-j)A_t.
$$

With the record, scale and counter known, this determines $j$.
Thus proportional single-pole totals preserve the ambiguity,
whereas one selected coincidence resolves it at every scale.

The result covers all positive integer multiples of these 828
records. Other pole records can have a different set of feasible
histories and require separate analysis.
