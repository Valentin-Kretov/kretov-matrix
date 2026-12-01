# Can one moving focus recover the geometry of an earlier moment?

## Fixed scan and target

Use the full periodic 27-site preparation from
[the minimum-readout test](minimum-readout-for-plane-incidence.md).
One observer uses the origin as its phase reference. The stimulated
axes A and B determine two other axes U and V in their plane.
Select one labeled endpoint on U and one on V before choosing the
old marked axis M. The old axis differs from both A and B.

The target is the position of M at tick 2: on U, on V, or outside
the plane. The focus reads U at tick 2 and V at tick 3.
Each reading is relative to the origin at its own acquisition tick.
The visits are passive; they do not modify the phase update.

Use the positive preparation. The negative preparation follows by
global sign reversal. At tick 2 the origin has phase +1. A selected
site on M has phase −1; an unmarked candidate has phase zero.

## What changes before the second visit?

Keep the previously specified regime $H(12,0)=-1$. Only two
additional response entries affect this scan:

$$
t=H(1,10),\qquad h=H(9,1).
$$

The origin reaches phase $1+t$ at tick 3. An unmarked candidate
reaches phase $1$ because it receives one positive proposal.
A marked candidate reaches $1+h$: its current phase was $-1$,
its previous phase was zero, and it receives nine positive
proposals and one negative proposal.

No values are assigned to $t$ or $h$ in deriving the readout.

## Complete two-reading table

Write $r_U(2)$ and $r_V(3)$ for the two readings relative to the
origin. All entries use arithmetic modulo three.

| Old mark at tick 2 | First reading $r_U(2)$ | Second reading $r_V(3)$ |
|---|---:|---:|
| Outside the plane | $-1$ | $-t$ |
| On U | $+1$ | $-t$ |
| On V | $-1$ | $h-t$ |

For a fixed law with known responses, the scan distinguishes all
three placements exactly when $h\ne0$. At $h=0$ the first and third
rows coincide for every $t$. Thus even a receiver that knows the
entire law and the exact reference-phase shift cannot distinguish
those two histories using this record.

For an observer that knows its own increment $t$ but has not
identified $h$, the quantity $r_V(3)+t$ gives a one-sided test:
a nonzero value certifies that V was marked. A zero value remains
compatible with both an unmarked V and a marked V with $h=0$.

Reversing the visit order exchanges U and V in the table.
At $h=0$, a mark on the first visited axis is identified; a mark
on the second can be confused with an outside mark. Changing the
order moves the ambiguity without removing it.

## Exact recovery using a retained phase

At tick 3 the two-layer state at V contains its tick-2 phase.
Consider a distinct readout protocol: when the focus arrives at V,
it may read that retained trit. The observer retains its own tick-2
reference for alignment. It can then compute

$$
D=r_U(2)-r_V(2)=\phi_U(2)-\phi_V(2).
$$

| Old mark | $D$ |
|---|---:|
| Outside the plane | 0 |
| On U | −1 |
| On V | +1 |

This comparison works for all $t$ and $h$. If the focus already
records the current phase at V, one extra retained trit is
sufficient. If its sole target is the earlier geometry, it may
request V's retained phase **instead of** its current phase.
In that protocol two visits and two site readings still suffice.

The update law establishes the existence of the previous phase
in the microscopic state. It does not specify which layer can be
transmitted to the focus. Recoverability and access are separate
claims.

## Independent finite verification

Python 3, standard library. The calculation constructs the lines
through each sampled site and evaluates its update from the endpoint
phases. It does not use the three-row table to generate the readings.

```python
from itertools import combinations, product

POINTS = tuple(product(range(3), repeat=3))
ORIGIN = (0, 0, 0)


def add(x, y, sign=1):
    return tuple((a + sign * b) % 3 for a, b in zip(x, y))


def neg(x):
    return add(ORIGIN, x, -1)


AXES = tuple(v for v in POINTS if any(v) and v < neg(v))
LINES = {
    x: [(add(x, d), add(x, d, -1)) for d in AXES]
    for x in POINTS
}


def proposal_counts(field, site):
    positive = negative = 0
    for left, right in LINES[site]:
        if field[left] == field[right]:
            delta = (field[left] - field[site]) % 3
            positive += delta == 1
            negative += delta == 2
    return positive, negative


trials = 0
for a, b in combinations(AXES, 2):
    endpoints = (add(a, b), add(a, b, -1))

    for m in AXES:
        if m in (a, b):
            continue
        marked = {m, neg(m)}
        field = dict.fromkeys(POINTS, 0)
        field[ORIGIN] = 1
        for axis in (a, b):
            field[axis] = field[neg(axis)] = 1
        for site in marked:
            field[site] = 2

        assert proposal_counts(field, ORIGIN) == (1, 10)

        for u, v in (endpoints, endpoints[::-1]):
            counts_v = proposal_counts(field, v)
            for t, h in product(range(3), repeat=2):
                response_v = {(1, 0): 1, (9, 1): h}[counts_v]
                next_v = (2 * field[v] + response_v) % 3
                next_center = (1 + t) % 3
                first = (field[u] - field[ORIGIN]) % 3
                second = (next_v - next_center) % 3

                expected_first = 1 if u in marked else 2
                expected_second = (h - t if v in marked else -t) % 3
                assert (first, second) == (expected_first, expected_second)

                retained_v = (field[v] - field[ORIGIN]) % 3
                recovered = (first - retained_v) % 3
                expected = 2 if u in marked else 1 if v in marked else 0
                assert recovered == expected
                trials += 1

assert trials == 15444
print("Verified both scan orders and all retained-phase recoveries.")
```

## Scope and next question

The result classifies a passive sequential readout, not the physical
duration of consciousness or the transmission speed of a phase.
No energy observable is used. The ternary signs in the recovery
table are derived differences rather than fitted class labels.

The next question is whether a current-layer-only focus can recover
the missing history by making one more visit under the same law.
The sharp case is $h=0$: take the two preparations that already
give identical first and second readings, return to U at tick 4,
and compare their third readings while enforcing the same H in
both trials. A difference would identify information carried back
into the current layer. An exact collision would bound what that
three-visit scan can recover.
