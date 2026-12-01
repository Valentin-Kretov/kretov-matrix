# A past axis leaves a two-site or four-site response in the present plane

## Question

A single observer at the origin reads the labeled shell of the
periodic 27-site cell. In the previous test, two placements of
the old axis gave the same center phase immediately after a new
pair of axes was stimulated. Can the observer distinguish those
placements through the induced response elsewhere in the cell?
Does the distinction necessarily reach the center's own phase
one tick later?

## Fixed preparation and observation

Use the [previous-axis intervention](previous-axis-and-center-response.md)
and retain its condition $H(12,0)=-1$. Normalize the applied sign
to $+1$ and the original phase reference to zero. Global reversal
supplies the negative preparation.

Let A and B be the new axes and let M be a distinct old axis.
Immediately before the update from tick 2 to tick 3:

- The origin and the four endpoints of A and B have phase $+1$.
- The two endpoints of M have phase $-1$.
- The other 20 shell sites have phase zero.
- At tick 1 only the origin had nonzero phase, equal to $+1$.

The primary observable is the number of those 20 previously zero
sites that change phase at tick 3. Excluding already occupied
sites is part of the readout, fixed before the comparison.

This readout compares the same labeled sites across two ticks.
In center-relative coordinates the observer must retain the change
of its own reference, or have an equivalent alignment reading.
A raw difference between two snapshots independently reset to
zero at the origin need not equal a site's phase change.

## Why four candidate sites arise

For two distinct sites $u,v$, the unique site for which they
are opposite endpoints is their midpoint. In the ternary cell
this midpoint is $-(u+v)$ because $2^{-1}=-1$ modulo three.

Consider a previously zero shell site. Its previous memory phase
was also zero. To respond, it needs an opposite pair with the
same nonzero phase.

The only negative pair consists of the endpoints of M. Its midpoint
is the origin. Among positive pairs, the origin paired with an
endpoint of A or B has its midpoint on that same active axis.
The two endpoints of a single active axis also have the origin
as midpoint. None of these pairs activates a previously zero site.

The remaining positive pairs choose one endpoint from A and one
from B. Their four distinct midpoints form the set

$$
Q=\{A+B,\ A-B,\ -A+B,\ -A-B\},
$$

where A and B in this formula denote any vector representatives.
Changing either representative's sign only permutes Q. Each site
in Q is the midpoint of exactly one of the four cross-axis pairs.

## Why the answer is two or four

The ternary plane spanned by A and B contains four axes. Two are
A and B themselves. The other two have their four endpoints at Q.

| Position of M | Sites of Q already occupied by M | Initially zero sites of Q that respond |
|---|---:|---:|
| In the plane, distinct from A and B | 2 | 2 |
| Outside the plane | 0 | 4 |

At each initially zero site of Q the proposal counts are $(1,0)$.
The stipulated one-axis response $H(1,0)=+1$ forces phase $+1$
at tick 3. All other initially zero sites have counts $(0,0)$
and stay at zero. No choice of an unresolved entry of H changes
this result.

The original tick-2 snapshot already identifies M if all labels
are retained. The new finding concerns the subsequent response:
plane membership determines **how many previously zero sites are
recruited by the same intervention**.

## Audit of the center phase at tick 4

To calculate the full tick-3 field, including the previously
occupied sites, four independent response entries are sufficient.
Take $H(1,10)$, $H(9,0)$, $H(9,1)$, and $H(8,0)$. Sign reversal
fixes their reversed entries. Their $3^4=81$ assignments are
algebraic possibilities under the current assumptions.

For each assignment, compare the tick-3 proposal counts at the
origin in the two geometries. If a pair of counts consults a new
entry of H, require the **same** value for that entry in both
trials and enforce polarity reversal. The outcomes are:

| Status of the tick-4 center comparison | Assignments |
|---|---:|
| Equal for every consistent completion | 3 |
| Equality or inequality depends on the completion | 78 |
| Different for every consistent completion | 0 |

For example, set all four listed entries to zero. The tick-4
update then consults $H(2,9)$ in the planar trial and $H(2,8)$
in the nonplanar trial. Existing constraints allow those values
to agree or differ. The evolution rule has reached a specific
unresolved choice; the shell result above remains exact.

## Reproduction

Python 3, standard library. The program checks all 858 placements
for the shell readout. It then audits the center using one
representative of each incidence class. All other members of
each class follow by invertible ternary relabeling because the
update uses axis counts and has no site-specific parameters.

```python
from collections import Counter
from itertools import combinations, product

V = tuple(product(range(3), repeat=3))
O = (0, 0, 0)


def neg(x):
    return tuple(-v % 3 for v in x)


axes = tuple(v for v in V if any(v) and v < neg(v))


def end(x, d, sign):
    return tuple((a + sign * b) % 3 for a, b in zip(x, d))


lines = {
    x: [(end(x, d, 1), end(x, d, -1)) for d in axes]
    for x in V
}


def prepare(a, b, m):
    field = dict.fromkeys(V, 0)
    field[O] = 1
    for axis, phase in ((a, 1), (b, 1), (m, 2)):
        field[axis] = field[neg(axis)] = phase
    return field


def counts(field, site):
    positive = negative = 0
    for left, right in lines[site]:
        if field[left] == field[right]:
            delta = (field[left] - field[site]) % 3
            positive += delta == 1
            negative += delta == 2
    return positive, negative


observed = Counter()
for a, b in combinations(axes, 2):
    plane = {
        tuple((i * x + j * y) % 3 for x, y in zip(a, b))
        for i, j in product(range(3), repeat=2)
    }
    for m in axes:
        if m in (a, b):
            continue
        field = prepare(a, b, m)
        proposals = [counts(field, x) for x in V if field[x] == 0]
        assert set(proposals) <= {(0, 0), (1, 0)}
        observed[m in plane, proposals.count((1, 0))] += 1

assert observed == {(True, 2): 156, (False, 4): 702}


def response(table, key):
    p, n = key
    if p == n:
        return 0
    if p > n:
        return table[p, n]
    return -table[n, p] % 3


a, b = (1, 0, 0), (0, 1, 0)
old_axes = ((1, 1, 0), (0, 0, 1))
comparison = Counter()

for t, u, v, w in product(range(3), repeat=4):
    table = {
        (1, 0): 1, (13, 0): 1, (12, 0): 2,
        (10, 1): -t % 3, (9, 0): u, (9, 1): v, (8, 0): w,
    }
    next_keys = []
    for m in old_axes:
        current = prepare(a, b, m)
        following = {}
        for x in V:
            previous = 1 if x == O else 0
            correction = response(table, counts(current, x))
            following[x] = (2 * current[x] - previous + correction) % 3
        assert following[O] == (1 + t) % 3
        next_keys.append(counts(following, O))

    unknown = sorted({
        (max(p, n), min(p, n)) for p, n in next_keys
        if p != n and (max(p, n), min(p, n)) not in table
    })
    differences = set()
    for values in product(range(3), repeat=len(unknown)):
        complete = dict(table)
        complete.update(zip(unknown, values))
        left, right = (response(complete, key) for key in next_keys)
        differences.add((left - right) % 3)

    if differences == {0}:
        comparison["always equal"] += 1
    elif 0 in differences:
        comparison["depends"] += 1
    else:
        comparison["always different"] += 1

assert comparison == {"always equal": 3, "depends": 78}
print("Shell placements:", dict(observed))
print("Tick-4 center comparison:", dict(comparison))
```

## Scope and next test

This is a finite result about prepared phase fields, not a physical
identification of the trits. It invokes no energy observable and
introduces no Euclidean distance. The four candidate sites are
defined entirely by addition and incidence within the ternary cell.

The count of all new responses is sufficient, but may be more
information than one observer needs. The next test is to fix a
reading protocol before the old axis is chosen and find the
minimum number of labeled comparisons in Q that separates the
planar and nonplanar preparations. This turns the global census
into a concrete question about the cost of one internal observation.
