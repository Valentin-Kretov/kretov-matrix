# Can one center distinguish where two axes are active?

## Fixed preparation and target

The cell has one observer at the center and 13 unoriented axes.
Set the previous and current center phases to zero. Select two
distinct axes and set both endpoints of each to `+`. Leave the
other 22 shell phases at zero. The measured target is the center
phase at the next tick.

There are 78 unordered choices of two axes. Every preparation has
the same memory, the same four positive endpoints, and the same
two positive axis proposals. Only their placement varies.

This test asks which placements a symmetry-preserving update is
allowed to distinguish. It does not assign physical constants to
sites or assume an update law for the full cell.

## Test 1. Retain the ternary points, lines, and center

Use the periodic cell over the field of three elements. Its axes
are the 13 one-dimensional subspaces of the three-dimensional
ternary vector space. Each axis contains the center and two
opposite nonzero points.

Any two distinct axes admit linearly independent representatives.
Extend these representatives to a basis. Do the same for any
second pair. The invertible map taking the first basis to the
second preserves the center, all lines, all incidences, and the
pairing of opposite sites. It takes the first preparation to the
second.

Therefore all 78 placements belong to one symmetry class. A
scalar center response that uses only these relations must be the
same on every placement. The argument does not require the phase
update itself to be linear: the linear map here relabels space.

As an independent check, enumeration of all 11,232 invertible
ternary matrices mapped a fixed pair onto each of the 78 target
pairs exactly 144 times.

## Test 2. Also retain the cubic shell structure

Now preserve the distinction between poles at face centers,
edge midpoints, and vertices. There are 3 face axes, 6 edge axes,
and 4 vertex axes. The 48 signed coordinate permutations are
the full symmetries of this cube with its center fixed.

Enumerating the images of every pair gives the following classes.
The direction examples use signed integer representatives.
Reversing either representative leaves the axis unchanged.

| Axis types | Representative pair | Placements |
|---|---|---:|
| Face, face | (1,0,0) and (0,1,0) | 3 |
| Face, edge | (1,0,0) and (0,1,1) | 6 |
| Face, edge | (1,0,0) and (1,1,0) | 12 |
| Face, vertex | (1,0,0) and (1,1,1) | 12 |
| Edge, edge | (1,1,0) and (1,−1,0) | 3 |
| Edge, edge | (1,1,0) and (1,0,1) | 12 |
| Edge, vertex | (1,1,0) and (1,−1,1) | 12 |
| Edge, vertex | (1,1,0) and (1,1,1) | 12 |
| Vertex, vertex | (1,1,1) and (1,1,−1) | 6 |
| **Total** | | **78** |

There is a direct count independent of matrix enumeration.
For example, each face axis has two edge axes with no shared
coordinate direction and four edge axes with a shared direction.
This gives 6 and 12 face–edge placements. Each edge axis likewise
has one other edge axis with the same two coordinate positions,
giving three unordered pairs of that kind. The remaining twelve
edge–edge pairs use different coordinate positions.

The coordinates in the table identify finite symmetry classes.
No Euclidean angle or length enters the phase update.

## What the central reading can establish

Under cubic symmetry, the four-site experiment can have at most
nine placement-dependent responses to specify, one per class.
Each individual next-phase reading still has just three possible
values. Consequently, a single reading cannot identify all nine
geometric classes. The distinct classes need not give different
responses at all.

Changing every `+` preparation to `−` supplies a polarity check:
a sign-reversal-symmetric rule must reverse its answer. The
positive pair preparation alone does not determine that answer.
Both candidate updates in the previous note pass the placement
symmetries because both ignore placement. They still disagree on
the next phase.

A proposal that two cubic-equivalent placements behave differently
must name the additional observable that distinguishes them.
A site-specific coupling or an oriented memory carried from a
previous tick could do so. Their presence and physical values
would need independent justification.

## Reproduction of the cubic classification

Python 3, standard library. The test forms each orbit explicitly.
It also checks an independent signature built from the numbers of
nonzero coordinates and the absolute integer dot product. The
signature is used only to verify the orbit partition.

```python
from itertools import combinations, permutations, product


def canonical(vector):
    first = next(value for value in vector if value)
    return vector if first > 0 else tuple(-value for value in vector)


def pair_signature(pair):
    a, b = pair
    types = sorted(sum(value != 0 for value in v) for v in pair)
    overlap = abs(sum(x * y for x, y in zip(a, b)))
    return (*types, overlap)


axes = sorted({
    canonical(v)
    for v in product((-1, 0, 1), repeat=3)
    if any(v)
})
pairs = set(combinations(axes, 2))
unseen = pairs.copy()
counts = {}

while unseen:
    pair = next(iter(unseen))
    orbit = set()
    for order in permutations(range(3)):
        for signs in product((-1, 1), repeat=3):
            image = [
                canonical(tuple(signs[i] * v[order[i]] for i in range(3)))
                for v in pair
            ]
            orbit.add(tuple(sorted(image)))

    signature = pair_signature(pair)
    assert orbit == {q for q in pairs if pair_signature(q) == signature}
    assert orbit <= unseen
    counts[signature] = len(orbit)
    unseen -= orbit

assert len(axes) == 13 and len(pairs) == 78
assert sorted(counts.values()) == [3, 3, 6, 6, 12, 12, 12, 12, 12]
print("Cubic placement classes:", sorted(counts.items()))
