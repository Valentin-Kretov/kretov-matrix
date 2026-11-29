# Predicting an eight-tick arrival from the initial phase record

## Measurement and scope

Use the nine-site periodic ring and the first-arrival observable
from [the four-tick study](local-prediction-of-four-tick-arrival.md).
Site 0 receives a known perturbation of sign $k$. Site $+1$ reads
its signed departure from the undisturbed advancing background.
The target is whether its **first** nonzero departure occurs at tick 8.

Let $s_i$ be the initial phase at site $i$. Write the initial record
relative to the source and oriented by the known impulse:

$$
n_i=k(s_i-s_0)\pmod 3.
$$

Since $k$ is $+1$ or $-1$, this normalization preserves the full
relative record. It puts globally shifted and sign-reversed versions
of an experiment in the same convention.

## Exact finite-domain criterion

Within the full family of advancing ring backgrounds, the first
arrival is at tick 8 exactly when the following pattern is present:

| Position relative to source | −3 | −2 | −1 | 0 | +1 | +2 |
|---|---:|---:|---:|---:|---:|---:|
| Normalized initial phase | + | + | 0 | 0 | 0 | − |

The central zero follows from the definition of relative phase.
The predictor therefore uses five relative readings besides the
source reference. No coefficient or timing threshold is fitted.

This criterion was obtained by exhaustive classification of the
specified finite domain. Its verification is internal to that
domain. Extension to other ring sizes or to the 27-site cell is open.

## Exactly where the five-site prediction fails

Consider the earlier record on positions $-2,-1,0,+1,+2$.
Among its 41 distinct normalized patterns on admissible backgrounds,
only `+ 0 0 0 −` occurs both with and without an eight-tick arrival.
Its 96 histories split as follows:

| Initial phase at −3, normalized | First arrival at +1 | Histories |
|---|---:|---:|
| + | 8 | 54 |
| − | 12 | 18 |
| − | 16 | 12 |
| − | 20 | 6 |
| − | 24 | 6 |

The zero value at position −3 is inadmissible for this pattern.
It would leave the `+` at position −2 between two zero neighbors,
which violates the advancing-background condition.

There is also a minimality result. With the source phase and kick
sign available, all subsets of the other eight initial site readings
were checked. No subset of four relative readings sufficed. Of the
56 subsets of five, only $\{-3,-2,-1,+1,+2\}$ separated every
delay-8 history from every other history. This is a minimum among
fixed selections of individual sites.

## A one-site counterexample

Digits below list sites 0 through 8 in order. The digit `2`
represents $-1$. Apply the same positive perturbation in both trials.

| Initial background | Only differing position | First right-hand arrival |
|---|---|---:|
| `002100110` | Site 6, equivalently −3, reads `+` | 8 |
| `002100210` | Site 6, equivalently −3, reads `−` | 16 |

All other initial phases, the previous-layer preparation, and the
update rule agree up to the phase change at that same site in the
prepared background. The receiver and the two sites immediately
around the source have identical initial readings in both trials.

## What happens during the eight ticks

Across all 54 delay-8 histories, the complete normalized deviation
field followed one trajectory. In the table, $e_j$ denotes a unit
departure at site $j$. Signs are relative to the injected impulse.

| Tick | Complete normalized departure |
|---|---|
| 0 | $e_0$ |
| 1 | $e_0+e_{-1}$ |
| 2 | $e_0-e_{-1}$ |
| 3 | $e_0-e_{-1}$ |
| 4 | $e_0+e_{-1}$ |
| 5 | $e_0$ |
| 6 | $0$ |
| 7 | $-e_0$ |
| 8 | $-e_0-e_{+1}$ |

The receiver thus first reads the opposite of the injected sign.
At tick 6 the visible departure vanishes at every site. The state
still includes the nonzero layer from tick 5. Its subtraction in
the next update produces the sign reversal at tick 7. This is a
test of the memory term; no energy observable has been defined.

A common phase shift leaves the criterion unchanged. Reversing
the signs of the background and the impulse preserves the normalized
trajectory. Reflecting the ring exchanges the roles of left and
right and reflects the predictor with the receiver.

## Reproduce the criterion and its minimality

Python 3, standard library. The code compares absolute and relative
evolution at each tick, tests the criterion on all labeled trials,
and searches every fixed set of up to five relative site readings.

```python
from itertools import combinations, product

SIZE = 9
ZERO = (0,) * SIZE


def select(layer):
    output = []
    for i, center in enumerate(layer):
        left = layer[i - 1]
        right = layer[(i + 1) % SIZE]
        output.append(left if left == right else center)
    return tuple(output)


def first_eight_ticks(background, kick):
    previous = tuple((s - 1) % 3 for s in background)
    current = ((background[0] + kick) % 3,) + background[1:]
    old_delta = ZERO
    delta = (kick,) + ZERO[1:]
    arrival = None
    path = []

    for tick in range(1, 9):
        following = tuple(
            (f + x - p) % 3
            for f, x, p in zip(select(current), current, previous)
        )
        local = tuple((s + b) % 3 for s, b in zip(background, delta))
        next_delta = tuple(
            (f - s + b - a) % 3
            for f, s, b, a in zip(select(local), background, delta, old_delta)
        )
        observed = tuple(
            (x - s - tick) % 3 for x, s in zip(following, background)
        )
        assert observed == next_delta
        if arrival is None and observed[1]:
            arrival = tick
        path.append(tuple(kick * value % 3 for value in observed))
        previous, current = current, following
        old_delta, delta = delta, next_delta

    return arrival, tuple(path)


records = {}
paths = set()
trials = hits = 0
for background in product(range(3), repeat=SIZE):
    if select(background) != background:
        continue
    for kick in (1, 2):
        normalized = tuple((kick * (s - background[0])) % 3 for s in background)
        arrival, path = first_eight_ticks(background, kick)
        actual = arrival == 8
        predicted = tuple(normalized[i] for i in (-3, -2, -1, 0, 1, 2)) == (
            1, 1, 0, 0, 0, 2
        )
        assert predicted == actual
        assert records.setdefault(normalized, actual) == actual
        trials += 1
        if actual:
            hits += 1
            paths.add(path)

assert (trials, hits, len(paths)) == (5598, 54, 1)


def separates(sites):
    labels = {}
    for record, outcome in records.items():
        key = tuple(record[i] for i in sites)
        if labels.setdefault(key, outcome) != outcome:
            return False
    return True


solutions = [
    sites
    for count in range(6)
    for sites in combinations(range(1, SIZE), count)
    if separates(sites)
]
assert solutions == [(1, 2, 6, 7, 8)]
print("Verified 54 eight-tick arrivals in 5,598 trials.")
print("Unique minimum set relative to the source:", solutions[0])
```

## Next question

The six-position record resolves delay 8 and leaves a specific
residual family of 42 histories with arrivals at 12, 16, 20, or
24 ticks. The next test is to determine which of the three remaining
sites first separates these outcomes. Comparing their full deviation
paths will test whether the longer delays share the observed
zero-layer and sign-reversal mechanism, or arise by a different
route through the same update rule.
```
