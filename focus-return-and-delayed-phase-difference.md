# What returns when the focus revisits a site?

## Fixed question and preparation

Continue the [sequential scan](sequential-focus-and-retained-phase.md).
There is one observer at the origin. Its first two visits read U
at tick 2 and V at tick 3. Fix the difficult case $H(9,1)=0$.
Compare the two histories that those visits cannot distinguish:

- **Outside:** the old marked axis lies outside the plane of A and B.
- **On V:** the old marked axis passes through the selected site V.

The source sign is positive; reversing all phases gives the negative
preparation. Keep $H(12,0)=-1$ and the same law in both trials.
The primary target is the third reading on returning to U at tick 4.
A separate diagnostic examines the same-tick difference at U and V.
The latter requires access to both tick-4 values.

## First result: the third visit has no universal decoder

At tick 3 the full fields require only three still-free entries:

$$
t=H(1,10),\qquad a=H(9,0),\qquad c=H(8,0).
$$

For each of their 27 assignments, compute the tick-3 field, obtain
the tick-4 proposal counts at U and the origin, and compare the
two origin-relative readings. Whenever a new entry of H is needed,
use one common value across both histories and enforce sign reversal.

| Result of returning to U at tick 4 | Assignments of $(t,a,c)$ |
|---|---:|
| The third readings coincide for every consistent completion | 3 |
| The difference between readings can take any of the three trits | 24 |
| The readings differ for every consistent completion | 0 |

The three forced coincidences occur at $a=c=-1$, for every $t$.
In this case even the **entire tick-3 phase field** agrees across
histories. Their tick-2 memory layers still differ. The return
reading at U cannot distinguish them.

For a concrete collision outside those three assignments, choose
$t=a=c=0$. The tick-4 proposal counts at (U, origin) are
$((1,7),(2,8))$ outside the plane and $((1,9),(2,9))$ on V.
Setting the newly consulted entries to zero gives the same
origin-relative reading, $+1$, in both trials.

## Second result: a difference that recovers its own past

At tick 3 both U and V have phase $+1$ in each history. In the
outside history all four candidate sites arose from zero. In the
on-V history, the two previously occupied endpoints finish at the
same $+1$ because $H(9,1)=0$.

There is a stronger symmetry within each tick-3 field. Choose A and
B as the first two coordinate directions and use $U=A+B$, $V=A-B$.
In the outside history choose the third direction along the old
axis. Reversing the B direction exchanges U and V, preserves the
stimulated axes as unoriented pairs, and fixes the outside mark.
In the planar history the old V mark has disappeared from the
four candidate-site values. The tick-3 field is again invariant
under the exchange: the four stimulated endpoints share one value,
the four candidate sites share one value, and the remaining shell
sites have zero phase.

Hence U and V have identical proposal counts within each history.
Their tick-4 updates contain the same present-phase contribution
and the same value of H. Subtraction leaves the exact identity

$$
\phi_U(4)-\phi_V(4)
= -\bigl(\phi_U(2)-\phi_V(2)\bigr)\pmod 3.
$$

| History | Difference at tick 2 | Difference at tick 3 | Difference at tick 4 |
|---|---:|---:|---:|
| Outside | 0 | 0 | 0 |
| On V | +1 | 0 | −1 |

The same identity holds for center-relative differences because
the origin phase cancels at each tick. No unresolved entry of H
appears in the result. The table concerns the stated preparation,
not an unrestricted conservation law for every field.

More generally, under this two-layer update, any two sites with
equal present phases and equal present corrections have next
phase difference equal to the negative of their previous phase
difference. The substantive step here was to establish both
equalities from the prepared cell rather than assume them.

## Reproduction

Python 3, standard library. The program builds the neighborhood
of every site, verifies the difference identity independently of
the geometric argument, and classifies the three-visit scan.

```python
from collections import Counter
from itertools import product

POINTS = tuple(product(range(3), repeat=3))
O = (0, 0, 0)
A, B = (1, 0, 0), (0, 1, 0)
U, V = (1, 1, 0), (1, 2, 0)
OUTSIDE = (0, 0, 1)


def neg(x):
    return tuple(-v % 3 for v in x)


def end(x, d, sign):
    return tuple((a + sign * b) % 3 for a, b in zip(x, d))


axes = tuple(v for v in POINTS if any(v) and v < neg(v))
lines = {
    x: [(end(x, d, 1), end(x, d, -1)) for d in axes]
    for x in POINTS
}


def prepared(old_axis):
    field = dict.fromkeys(POINTS, 0)
    field[O] = 1
    for axis, value in ((A, 1), (B, 1), (old_axis, 2)):
        field[axis] = field[neg(axis)] = value
    return field


def counts(field, site):
    positive = negative = 0
    for left, right in lines[site]:
        if field[left] == field[right]:
            delta = (field[left] - field[site]) % 3
            positive += delta == 1
            negative += delta == 2
    return positive, negative


def response(table, key):
    p, n = key
    if p == n:
        return 0
    if p > n:
        return table[p, n]
    return -table[n, p] % 3


classification = Counter()
for t, a, c in product(range(3), repeat=3):
    law = {
        (1, 0): 1, (13, 0): 1, (12, 0): 2,
        (10, 1): -t % 3, (9, 0): a, (9, 1): 0, (8, 0): c,
    }
    trials = []
    for mark in (OUTSIDE, V):
        x = prepared(mark)
        z = {
            site: (
                2 * x[site] - int(site == O)
                + response(law, counts(x, site))
            ) % 3
            for site in POINTS
        }
        assert z[U] == z[V]
        assert counts(z, U) == counts(z, V)
        trials.append((x, z))

    assert (trials[0][1] == trials[1][1]) == (a == c == 2)

    required = set()
    for _, z in trials:
        for site in (U, V, O):
            p, n = counts(z, site)
            if p != n:
                required.add((max(p, n), min(p, n)))
    unknown = sorted(required - law.keys())

    differences = set()
    for values in product(range(3), repeat=len(unknown)):
        complete = dict(law)
        complete.update(zip(unknown, values))
        readings = []
        for x, z in trials:
            next_phase = {
                site: (
                    2 * z[site] - x[site]
                    + response(complete, counts(z, site))
                ) % 3
                for site in (U, V, O)
            }
            assert (next_phase[U] - next_phase[V]) % 3 == (x[V] - x[U]) % 3
            readings.append((next_phase[U] - next_phase[O]) % 3)
        differences.add((readings[0] - readings[1]) % 3)

    classification[tuple(sorted(differences))] += 1

assert classification == {(0,): 3, (0, 1, 2): 24}
print("Verified the return-scan classification and the delayed difference.")
```

## Next test

Keep one focus and prohibit simultaneous access to U and V.
Determine whether either site, or the origin, carries a single
available local comparison equivalent to the tick-4 difference.
Specify the layer actually read and the tick of delivery. If no
existing readout supplies it, retain the distinction between
information present in the field and information accessible along
one observer's scan path.
