# Can an axis disappear from one snapshot and return on the next tick?

## Question and scope

One center reads the 26 labeled shell positions of the periodic cell
over the field of three elements. A previous test showed what an
observer could distinguish *if* an axis mark were available. This
test asks whether the existing two-layer phase memory can make that
mark available again after a snapshot has lost all directional
information.

Every site is updated simultaneously. Only the origin is the
observer. Updating the other sites requires no additional observers.

## Preparation and readout

Choose one axis M through the origin and a nonzero trit k. At tick
−1 all phases are zero. At tick 0 the two endpoints of M have phase
k. The origin and the other 24 sites have phase zero.

The observer reads the full labeled vector of shell phases relative
to the origin. The axis is recoverable from a snapshot when that
record distinguishes M from every other possible marked axis.

## Update class

Use the count-based extension introduced in
[the thirteen-axis compatibility test](thirteen-axis-update-compatibility.md).
At each site y and for each of its 13 local axes, let l and r be
the endpoint phases and c the current phase of y. The signed
proposal is zero if l and r differ; if they agree, it is l − c.

Let P and N count the positive and negative proposals. With p the
previous phase at the same site, the update is

$$
c_{\mathrm{next}}=2c-p+H(P,N)\pmod 3.
$$

The same H is used everywhere. The prior conditions include
polarity reversal, reproduction of a single active-axis proposal,
and reproduction of a unanimous proposal. In particular,

$$
H(0,0)=0,\quad H(1,0)=+1,\quad H(0,1)=-1.
$$

They leave the twelve-against-zero response undetermined. Write
$h=H(12,0)$. Polarity reversal then gives $H(0,12)=-h$.
The test covers all three values of h.

## First tick: where the choice of law first matters

At the origin, the two marked sites are opposite endpoints on M.
Their proposal is k; all twelve other proposals are zero.
The origin therefore reaches phase k for every admissible H.

At any other initially zero site, the two marked endpoints cannot
form an opposite pair. A pair has a unique midpoint in the ternary
cell, and for these two endpoints the midpoint is the origin.
Thus every initially zero site outside the origin stays at zero.

At either marked endpoint, the other marked endpoint lies on the
line containing the origin. That line presents one k and one zero,
giving zero proposal. On each of the other twelve axes both
endpoints are zero, so each proposal is −k. Substitution gives
the same new phase at both marked sites:

$$
c_{\mathrm{end}}(1)=2k-kh\pmod 3.
$$

| Value of h | Phase at the origin | Phase at the two marked endpoints | Phase at the other 24 shell sites |
|---|---|---|---|
| 0 | k | −k | 0 |
| +1 | k | k | 0 |
| −1 | k | 0 | 0 |

In the first two rows, the labeled shell record identifies M.
In the last row, every shell reading relative to the origin equals
−k. All 13 choices of M produce the same record, even when k is
known and every current site is read exactly.

## Second tick in the indistinguishable case

Set h = −1. At tick 1 only the origin has nonzero phase k.

At each shell site the current phase is zero. At most one endpoint
among its neighbors has nonzero phase, so every signed proposal
is zero. Its next phase is the negative of its previous phase.
Exactly the two originally marked sites therefore acquire −k.

At the origin, every axis now has two zero endpoints and gives
proposal −k. Unanimity fixes its next phase at $2k-k=k$.
Consequently the observer at tick 2 reads

$$
r(y)=
\begin{cases}
+k,&y\text{ is an originally marked endpoint},\\
-k,&y\text{ is any other shell site}.
\end{cases}
$$

The first line uses $-k-k=+k$ modulo three. It is the relative
reading; the absolute endpoint phase is −k.

This return is forced for every update in the stated class having
h = −1. No other undetermined entry of H enters the second step.
The directional information at tick 1 resides in the previous
layer of the two endpoints. The observer can recover it from the
current shell at tick 2. Instantaneous access to a labeled
snapshot is the readout assumption of this test.

## Independent finite check

Python 3, standard library. The direct calculation constructs all
13 axes about each site and updates all 27 positions. Its default
completion uses addition of proposals; the twelve-proposal entry
is varied across all three allowed responses. The derivation
above shows why other unspecified entries cannot affect the claims
tested here.

```python
from itertools import product

SITES = tuple(product(range(3), repeat=3))
ORIGIN = (0, 0, 0)


def negative(v):
    return tuple((-x) % 3 for x in v)


AXES = tuple(v for v in SITES if any(v) and v < negative(v))


def endpoint(site, axis, sign):
    return tuple((x + sign * d) % 3 for x, d in zip(site, axis))


def correction(positive, negative_count, h):
    if (positive, negative_count) == (12, 0):
        return h
    if (positive, negative_count) == (0, 12):
        return -h
    return positive - negative_count


def step(previous, current, h):
    following = {}
    for site in SITES:
        center = current[site]
        positive = negative_count = 0
        for axis in AXES:
            left = current[endpoint(site, axis, -1)]
            right = current[endpoint(site, axis, 1)]
            if left == right:
                delta = (left - center) % 3
                positive += delta == 1
                negative_count += delta == 2

        response = correction(positive, negative_count, h)
        following[site] = (2 * center - previous[site] + response) % 3
    return following


assert len(AXES) == 13
zero = dict.fromkeys(SITES, 0)
trials = 0

for axis, kick, h in product(AXES, (1, 2), (0, 1, 2)):
    marked = {axis, negative(axis)}
    initial = zero.copy()
    for site in marked:
        initial[site] = kick

    first = step(zero, initial, h)
    assert first[ORIGIN] == kick
    for site in SITES:
        if site == ORIGIN:
            continue
        expected = (2 * kick - kick * h) % 3 if site in marked else 0
        assert first[site] == expected

    if h == 2:  # residue 2 represents -1
        second = step(initial, first, h)
        assert second[ORIGIN] == kick
        for site in SITES:
            if site == ORIGIN:
                continue
            first_reading = (first[site] - first[ORIGIN]) % 3
            second_reading = (second[site] - second[ORIGIN]) % 3
            assert first_reading == (-kick) % 3
            expected = kick if site in marked else (-kick) % 3
            assert second_reading == expected

    trials += 1

assert trials == 78
print("Verified 13 axes, two input signs, and three twelve-axis responses.")
```

## What this establishes and what remains open

The same phase memory used in the one-axis model can preserve an
axis through a directionally uniform shell snapshot in the full
periodic cell. Whether that uniform snapshot occurs depends on
one specified entry of the still-underdetermined update law.
No energy observable or physical spin identification is assumed.

The next discriminating test is to compare observation and causal
use of the mark. When M reappears at tick 2, the observer can
identify it from labeled endpoint readings. Does M also alter a
subsequent center update when a new pair of axes is activated?
For a count-based law, that requires a difference in the actual
proposal counts or center memory. A difference visible only in
the labels can be recorded by the observer while giving exactly
the same next center phase.
