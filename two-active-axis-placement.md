# Can one center distinguish where two axes are active?

## Question

The 0–26–27 cell has one observer at the center and 13 axes.
Each axis consists of two opposite shell sites. This test asks
whether the placement of two active axes can affect the next
center phase under the symmetries already used in the model.

The result depends on which relations the update preserves.
Ternary point-line incidence gives one placement class.
Preserving the cubic shell structure gives nine.

## Fixed preparation and readout

Set the previous and current center phases to zero. Select two
distinct axes and set both endpoints of each to `+`. Leave the
other 22 shell phases at zero. The target is the center phase
at the next tick.

There are $\binom{13}{2}=78$ unordered placements. Each has the
same four positive endpoints, the same center memory, and the same
two positive axis proposals. Only the positions of the active
axes vary.

The calculation determines which placements a symmetric update
may distinguish. It does not choose the update or predict its
output trit.

## Test 1. Preserve ternary points, lines, and the center

Represent the periodic cell by the vector space $\mathbb F_3^3$.
Each of its 13 axes is a one-dimensional subspace containing
the center and two nonzero points. A vector and its negative
specify the same axis.

Choose one representative on each of two distinct axes. They
are linearly independent and can be extended to a basis. Do the
same for any target pair of axes. The map taking the first basis
to the second is invertible. It preserves the center, all lines,
and membership of points in lines. It carries the first
preparation to the second.

Therefore **all 78 placements belong to one class** under these
spatial relabelings. A scalar response that preserves these
relabelings must give the same answer for all 78. The argument
places no linearity requirement on the phase dynamics: the linear
map acts on the site labels.

The finite check below enumerates all 11,232 invertible ternary
matrices. Each target pair occurs exactly 144 times as the image
of a fixed reference pair.

## Test 2. Preserve the cubic shell structure

Now require a relabeling to preserve the cube. Its 13 axes consist
of 3 face axes, 6 edge axes, and 4 vertex axes. Applying all 48
signed coordinate permutations gives exactly nine classes.

The table gives one representative of each class. Reversing either
vector leaves its axis unchanged.

| Axis types | Representative pair | Placements |
|---|---|---:|
| Face, face | `(1,0,0)` and `(0,1,0)` | 3 |
| Face, edge | `(1,0,0)` and `(0,1,1)` | 6 |
| Face, edge | `(1,0,0)` and `(1,1,0)` | 12 |
| Face, vertex | `(1,0,0)` and `(1,1,1)` | 12 |
| Edge, edge | `(1,1,0)` and `(1,-1,0)` | 3 |
| Edge, edge | `(1,1,0)` and `(1,0,1)` | 12 |
| Edge, vertex | `(1,1,0)` and `(1,-1,1)` | 12 |
| Edge, vertex | `(1,1,0)` and `(1,1,1)` | 12 |
| Vertex, vertex | `(1,1,1)` and `(1,1,-1)` | 6 |
| **Total** | | **78** |

For example, fix the face axis `(1,0,0)`. Two edge axes have zero
first coordinate; four have a nonzero first coordinate. Repeating
this count for all three face axes gives the two face–edge classes
of sizes 6 and 12. This distinction can be made from coordinate
incidence without measuring an angle.

## What one observer can infer

Under cubic symmetry, specifying the response for one representative
per class covers all 78 preparations. Nine classes means nine cases
to test. It does not require nine different responses: the next
center phase has only three possible values.

The two candidate updates in
[the thirteen-axis compatibility test](thirteen-axis-update-compatibility.md)
depend only on the counts of positive and negative proposals. Both
therefore treat all 78 placements identically, yet they predict
opposite signs for this preparation. Placement symmetry alone
cannot choose between them.

Reversing every prepared sign gives a separate check. Any update
that preserves polarity reversal must reverse its predicted center
phase. An assertion that two cube-equivalent placements respond
differently requires an additional observable, such as a retained
directional phase relation from a previous tick.

## Reproduction

Run the following code with Python 3. It uses only the standard
library. The first calculation checks the ternary incidence result.
The second independently forms the cubic orbits and verifies all
nine class sizes.

```python
from collections import Counter
from itertools import combinations, permutations, product


def ternary_axis(vector):
    """Identify a nonzero ternary vector with its negative."""
    opposite = tuple((-value) % 3 for value in vector)
    return min(vector, opposite)


def determinant(a, b, c):
    """Return the determinant of three columns modulo three."""
    return (
        a[0] * (b[1] * c[2] - b[2] * c[1])
        - a[1] * (b[0] * c[2] - b[2] * c[0])
        + a[2] * (b[0] * c[1] - b[1] * c[0])
    ) % 3


def check_ternary_incidence():
    vectors = list(product(range(3), repeat=3))
    images = Counter()

    for a, b, c in product(vectors, repeat=3):
        if determinant(a, b, c) == 0:
            continue
        # The first two columns are the images of two reference axes.
        pair = tuple(sorted((ternary_axis(a), ternary_axis(b))))
        images[pair] += 1

    assert sum(images.values()) == 11232
    assert len(images) == 78
    assert set(images.values()) == {144}
    print("Ternary incidence: 1 class containing 78 placements.")


def cubic_axis(vector):
    """Use the representative with positive first nonzero entry."""
    first = next(value for value in vector if value != 0)
    if first > 0:
        return vector
    return tuple(-value for value in vector)


def pair_signature(pair):
    """Record the two axis types and their unsigned overlap."""
    a, b = pair
    types = sorted(sum(value != 0 for value in axis) for axis in pair)
    overlap = abs(sum(x * y for x, y in zip(a, b)))
    return types[0], types[1], overlap


def check_cubic_structure():
    axes = sorted({
        cubic_axis(vector)
        for vector in product((-1, 0, 1), repeat=3)
        if any(vector)
    })
    pairs = set(combinations(axes, 2))
    unseen = pairs.copy()
    counts = {}

    while unseen:
        pair = min(unseen)
        orbit = set()

        for order in permutations(range(3)):
            for signs in product((-1, 1), repeat=3):
                image = []
                for axis in pair:
                    transformed = tuple(
                        signs[i] * axis[order[i]] for i in range(3)
                    )
                    image.append(cubic_axis(transformed))
                orbit.add(tuple(sorted(image)))

        signature = pair_signature(pair)
        signature_class = {
            candidate for candidate in pairs
            if pair_signature(candidate) == signature
        }
        assert orbit == signature_class
        assert orbit <= unseen
        counts[signature] = len(orbit)
        unseen -= orbit

    expected = {
        (1, 1, 0): 3,
        (1, 2, 0): 6,
        (1, 2, 1): 12,
        (1, 3, 1): 12,
        (2, 2, 0): 3,
        (2, 2, 1): 12,
        (2, 3, 0): 12,
        (2, 3, 2): 12,
        (3, 3, 1): 6,
    }
    assert len(axes) == 13
    assert len(pairs) == 78
    assert counts == expected
    print("Cubic structure: 9 classes containing 78 placements.")


if __name__ == "__main__":
    check_ternary_incidence()
    check_cubic_structure()
```

## Next test

Keep the current four-site preparation and both center phases
fixed. Vary only the preceding shell configuration. Specify which
relation from that earlier configuration the one observer retains.

Then repeat the symmetry test with that retained relation included.
If it separates two formerly equivalent placements, identify the
smallest sufficient record. If it does not, those placements remain
indistinguishable under the stated memory and symmetry assumptions.
