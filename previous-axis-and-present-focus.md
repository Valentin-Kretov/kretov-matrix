# What can one center infer from a retained axis?

## Question

In the [two-axis placement test](two-active-axis-placement.md), all
78 pairs of active axes were equivalent when only ternary points,
lines, and their incidences were preserved. Can a previous event
supply an internal reference that distinguishes some of these pairs?

The test compares two memory conditions. In the first, the center
retains only the sign of a previous event. In the second, its
available record also identifies the unoriented axis on which that
event occurred. This is a conditional test of information. It does
not add an axis register to the evolution law.

## Fixed preparation and observable

Use the periodic cell over the field of three elements. Its 13
axes are the one-dimensional subspaces of the three-dimensional
ternary space. Each axis contains the center and two opposite
nonzero sites.

At the present tick, two distinct axes A and B have positive
departures at both endpoints. The other endpoints have zero
departure. The pair is unordered. The center phase and its
previous phase are held fixed across trials.

At the preceding tick, an event of fixed sign occurred on one
axis M. No end of M is preferred. The target is a relation
available to one observer:

**What is the position of the remembered axis M relative to
the present pair {A, B}?**

The target is specified before choosing an update rule. No
numerical output phase is assigned to the answer.

## A sign without an axis preserves the original ambiguity

Every invertible ternary change of spatial coordinates preserves
the center, incidence, and a scalar phase sign. Such transformations
can carry any unordered pair of distinct axes to any other pair.
Retaining the same scalar sign in every trial leaves all 78
placements in one class.

This statement concerns incidence-preserving spatial relabelings.
The separate cubic test retains additional structure and therefore
has a different symmetry group.

## An identified past axis gives exactly three classes

Two distinct axes A and B span one ternary plane. This plane
contains four axes: its eight nonzero vectors form four opposite
pairs. Determine first whether M is active and then whether it
belongs to that plane.

| Relation | Placements for fixed M |
|---|---:|
| M is A or B | 12 |
| M is distinct from A and B and belongs to their plane | 12 |
| M lies outside their plane | 54 |

**Count.** If M is active, its partner can be any of the other
12 axes. There are four planes through M: each contains three
other axes, and each other axis determines exactly one such plane
with M. In each of these four planes, choose two of the three
remaining axes. This gives another 12 pairs. The remaining
78 − 12 − 12 = 54 pairs span planes that exclude M.

**Why these are complete symmetry classes.** If M is active,
representatives of M and its partner can be extended to a basis.
If M lies outside the pair's plane, representatives of M, A, and B
already form a basis. Matching the corresponding bases gives an
invertible map preserving M in either case.

In the remaining case, choose representatives a and b on A and B.
A representative of M has two nonzero coefficients in that basis.
Rescaling a and b absorbs those coefficients, so M can be represented
by a+b. Any second arrangement of this type has the same form.
Map the two plane bases to one another and extend the map in the
third direction. This proves transitivity within the middle class.
Membership and incidence prevent a map preserving M from exchanging
different classes.

## Why remembering only overlap loses information

Take M along (1,0,0). In one trial take A along (0,1,0) and B
along (1,1,0). Neither active axis equals M, but their plane
contains M because (1,1,0) − (0,1,0) = (1,0,0).

In a second trial take A along (0,1,0) and B along (0,0,1).
Again neither active axis equals M. This time their plane
excludes M. An overlap check gives the same answer in both
trials; the ternary incidence reading distinguishes them.

## Memory cost and physical scope

After comparison, one trit has sufficient capacity to report
which of the three classes occurred. Assigning symbols to the
classes would be an encoding convention.

Retaining the identity of M before the future pair is known
has a different cost. If the mark has disappeared and only a
local register is available, all 13 possible past axes must be
distinguishable to answer correctly for every future pair.
Indeed, for two different possible memories M and N, choose a
future pair containing M and excluding N. The required answers
already differ on active membership. Two trits encode only nine
possibilities; three trits suffice given a fixed site labeling.

A persistent mark in the shell could instead carry the axis
identity in its location. The current result establishes neither
a writing mechanism nor a lifetime for such a mark. Those are
dynamical questions. No energy or physical spin is inferred
from the number of classes.

## Independent finite verification

Python 3, standard library. The calculation enumerates spatial
relabelings rather than assigning a preferred spatial direction.
The coordinate choice for the marked axis is arbitrary.

```python
from collections import Counter
from itertools import combinations, product


def axis(v):
    opposite = tuple((-x) % 3 for x in v)
    return min(v, opposite)


def determinant(a, b, c):
    return sum(
        a[i] * (
            b[(i + 1) % 3] * c[(i + 2) % 3]
            - b[(i + 2) % 3] * c[(i + 1) % 3]
        )
        for i in range(3)
    ) % 3


vectors = list(product(range(3), repeat=3))
axes = sorted({axis(v) for v in vectors if any(v)})
marked = axis((1, 0, 0))
pairs = set(combinations(axes, 2))

stabilizer = []
for a, b, c in product(vectors, repeat=3):
    if not determinant(a, b, c) or axis(a) != marked:
        continue
    mapping = {}
    for v in axes:
        image = tuple(
            (v[0] * a[i] + v[1] * b[i] + v[2] * c[i]) % 3
            for i in range(3)
        )
        mapping[v] = axis(image)
    stabilizer.append(mapping)

assert len(stabilizer) == 864


def relation(pair):
    a, b = pair
    if marked in pair:
        return "active"
    if determinant(marked, a, b) == 0:
        return "in plane"
    return "outside plane"


counts = Counter(map(relation, pairs))
assert counts == {"active": 12, "in plane": 12, "outside plane": 54}

for name in counts:
    expected = {pair for pair in pairs if relation(pair) == name}
    a, b = min(expected)
    orbit = {
        tuple(sorted((mapping[a], mapping[b])))
        for mapping in stabilizer
    }
    assert orbit == expected

print("Verified all 78 placements and all three symmetry classes.")
```

## Next test

Keep the existing two-layer memory and avoid assuming an internal
axis register. Prepare a signed disturbance on one axis. Follow
the endpoint readings to the tick at which the center must respond
to a new pair. Can the center identify M from relations still
present in the shell at that tick?

If two distinct past axes produce the same available record but
different incidence classes for the same new pair, that record
is insufficient. If the mark is recoverable, specify the reading
operation and its lifetime before using it to constrain the next
center phase.
