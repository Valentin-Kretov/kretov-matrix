# The minimum readout for recognizing a past axis in the present plane

## Fixed question and preparation

Use the [previously tested intervention](plane-incidence-in-the-shell-response.md).
There is one observer at the origin. Two known axes A and B receive
the new impulse. The old axis M is distinct from both. The task is
to decide whether M lies in their ternary plane.

Fix the positions to be read before M is chosen. Compare three
observable records: the prepared snapshot at tick 2, the transitions
from tick 2 to tick 3, and the final snapshot at tick 3 alone.

For a positive impulse, the origin has phase +1 at tick 2, the
endpoints of M have phase −1, and the endpoints of A and B have
phase +1. The analysis retains the previously specified regime
$H(12,0)=-1$. Global sign reversal gives the negative preparation.

## Two preselected sites suffice

The four candidate sites are

$$
Q=\{A+B,-A-B,A-B,-A+B\}.
$$

They form the two remaining axes of the plane. Call these axes
$U=\langle A+B\rangle$ and $V=\langle A-B\rangle$. Choosing a
different sign convention for A or B may exchange U and V. The
protocol is unchanged: read one endpoint from each.

At tick 2 the selected sites have the following phases, with
the common initial phase chosen as zero:

| Old axis | Reading on U | Reading on V |
|---|---:|---:|
| M outside the plane | 0 | 0 |
| M = U | −1 | 0 |
| M = V | 0 | −1 |

The observer may subtract its own phase from both readings.
Their difference is unchanged. With the displayed sign convention
and column order, the single comparison
$r(U)-r(V)$ gives respectively $0,-1,+1$.

Thus **two site readings give one ternary comparison**. That one
comparison distinguishes all three rows, including which remaining
axis carries the mark. If only plane membership is wanted, equality
of the readings suffices. The observable still preserves the two
different signed outcomes.

## Why one site fails

Choose any one site on U. A preparation with M = V gives exactly
the same reading there as a preparation with M outside the plane.
The same argument applies after exchanging U and V. Reading both
ends of U does not resolve the ambiguity: both ends have identical
phases in every preparation under test.

In fact, for the prepared snapshot, permitting a single chosen
site anywhere in the cell cannot improve this bound. A site on
A, B, or the origin is fixed. A site outside the plane can miss an
outside mark on another axis. A site on U or V misses the other
planar mark. In each case a planar and a nonplanar preparation
share that one reading.

This lower bound concerns labeled point samples. A primitive
device that directly measures a difference across two sites would
already be using both positions in one operation.

## Reading the induced response

For each chosen site define *newly excited* to mean that its
phase was zero at tick 2 and became +1 at tick 3, in the chosen
preparation frame. The previous shell-response result gives:

| Old axis | Site on U newly excited | Site on V newly excited |
|---|---|---|
| M outside the plane | Yes | Yes |
| M = U | No | Yes |
| M = V | Yes | No |

These entries describe observed transitions. Recognizing the
initial geometry from a static pair and verifying its later
dynamical effect are distinct measurements. A single observer
may perform either, provided its protocol retains the required
source snapshots and phase reference. Sequential sampling of a
changing field requires a separate timing check.

## Counterexample for final phases alone

On an occupied endpoint of M in the planar trial, the tick-2
phase is −1, its tick-1 phase was zero, and its proposal counts
are $(P,N)=(9,1)$. Its tick-3 absolute phase is therefore

$$
2(-1)-0+H(9,1)=1+H(9,1)\pmod 3.
$$

The previously imposed conditions allow $H(9,1)=0$. Under that
choice the occupied endpoint finishes at +1. Every previously
zero candidate in Q also finishes at +1 by the single-axis rule.
In the nonplanar trial all four candidates likewise finish at +1.
The origin has the same tick-3 phase in both trials, since its
proposal counts are $(1,10)$ in both.

Consequently even all four **final center-relative readings in Q**
can coincide under the same law. The transition records still
separate the trials: two new excitations in the planar case,
four in the nonplanar case. This counterexample does not claim
that the complete 27-site final fields coincide.

## Exhaustive placement check

For each of the 78 choices of {A,B} there are six unordered ways
to sample two of the four candidates. Four ways take one site
from each axis and succeed. Two ways take opposite ends of one
axis and fail. Each placement was tested against all 11 possible
old axes distinct from A and B.

Python 3, standard library. The enumeration compares labeled
records without assuming in advance which sample pairs succeed.

```python
from collections import Counter, defaultdict
from itertools import combinations, product

points = tuple(product(range(3), repeat=3))


def neg(x):
    return tuple(-v % 3 for v in x)


axes = tuple(v for v in points if any(v) and v < neg(v))
results = Counter()
trials = 0

for a, b in combinations(axes, 2):
    candidates = {
        tuple((i * x + j * y) % 3 for x, y in zip(a, b))
        for i, j in product((1, -1), repeat=2)
    }
    assert len(candidates) == 4

    for u, v in combinations(sorted(candidates), 2):
        labels = defaultdict(set)

        for m in axes:
            if m in (a, b):
                continue
            marked = {m, neg(m)}
            planar = bool(candidates & marked)
            phase_u = -1 if u in marked else 0
            phase_v = -1 if v in marked else 0
            difference = (phase_u - phase_v) % 3
            labels[difference].add(planar)
            trials += 1

        succeeds = all(len(possible) == 1 for possible in labels.values())
        assert succeeds == (u != neg(v))
        results[succeeds] += 1

assert trials == 5148
assert results == {True: 312, False: 156}
print("Verified all 5,148 placements and histories.")
```

## What remains open

This result specifies the information content of two observations.
It does not establish that the center's update H retains their
signed difference. A count-based update can discard a distinction
that is perfectly readable in the shell.

The next test can now use a fixed, minimal readout. Let the one
focus visit U and V on successive ticks instead of granting it
a simultaneous snapshot. Determine which old-axis placements
then give identical records, whether reversing the visit order
changes the ambiguity, and which reference or memory trit, if
any, restores the missing distinction.
