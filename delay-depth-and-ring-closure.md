# Long delays, phase memory, and propagation around a closed ring

## Measurement fixed before testing

Keep the two-layer rule, source at site 0, and receiver at site 1
from [the eight-tick study](local-prediction-of-eight-tick-arrival.md).
Arrival is the first tick at which the receiver departs from its
known advancing background. An arrival counts regardless of route.

For initial background $s$ and known source perturbation $k=\pm1$,
write $n_i=k(s_i-s_0)$ modulo three. All signs below use this
source-relative convention. Consider the unresolved initial pattern

| Site | −3 | −2 | −1 | 0 | +1 | +2 |
|---|---:|---:|---:|---:|---:|---:|
| Normalized phase | − | + | 0 | 0 | 0 | − |

The remaining sites on the nine-site ring are −4, −5, and −6.
The question is which of their readings determines the arrival.

## The 42 histories on the nine-site ring

Starting at site −1 and moving left, compare the initial trits
with the repeating word `0 + −`. Let $L$ be the number of consecutive
matches before the first mismatch. For the 42 histories in this
family, the exact finite-domain prediction is $T=4L$.

| Additional readings needed | $L$ | First arrival $T$ | Labeled histories |
|---|---:|---:|---:|
| Site −4 differs from `0` | 3 | 12 | 18 |
| Site −4 is `0`; site −5 differs from `+` | 4 | 16 | 12 |
| Sites −4, −5 are `0 +`; site −6 differs from `−` | 5 | 20 | 6 |
| Sites −4, −5, −6 are `0 + −` | 6 | 24 | 6 |

Thus site −4 alone distinguishes delay 12 from every later arrival.
Only the unresolved branches require another reading. These are
counts of admissible initial states, without a probability measure.

There are seven normalized backgrounds. Each represents three choices
of common phase and two choices of impulse sign, giving the 42
labeled histories. Absolute-phase evolution and evolution of the
departures from the background gave identical fields at every tick.

## A common final sequence

Let $b(t)$ denote the normalized departure of the entire ring and
let $e_i$ denote a unit departure at site $i$. Each of the seven
normalized histories satisfies

$$
b(T-2)=0,\qquad b(T-1)=-e_0,\qquad b(T)=-e_0-e_1.
$$

The zero at $T-2$ extends over every site. The previous layer
still retains the perturbation. This is why a complete instantaneous
phase snapshot can look undisturbed immediately before a response.
The two-layer state distinguishes that snapshot from an undisturbed
history. This result concerns phase information. No energy or
energy conservation law has been specified.

## Transfer test with the predictor frozen

Keep the update rule, readout, six specified initial phases, and
prediction $T=4L$. Change only the number of sites. Enumerate all
normalized advancing backgrounds in the selected family. The nine-site
case was used to identify the pattern; sizes 10 through 14 test its
transfer.

| Ring size | Normalized backgrounds | Predictions disagreeing with evolution |
|---:|---:|---:|
| 9 | 7 | 0 |
| 10 | 18 | 0 |
| 11 | 41 | 1 |
| 12 | 95 | 0 |
| 13 | 230 | 0 |
| 14 | 561 | 1 |

Every listed background reached the receiver within the simulated
window. The two disagreements disprove a universal $T=4L$ rule.

### Where the prediction first fails

Use `2` for the residue `−1`. The strings list sites from 0 upward.

| Background | Predicted tick | Observed tick |
|---|---:|---:|
| `00210210210` | 40 | 19 |
| `00210210210210` | 52 | 25 |

For the 11-site witness, first departures in the direction
$0,-1,-2,\ldots,-10$ occur at ticks

`0, 1, 3, 5, 7, 9, 11, 13, 15, 17, 19`.

The final site is the receiver because $-10=+1$ on this ring.
The 14-site witness has the same ordering through tick 25.
The leftward disturbance reaches the receiver around the periodic
boundary. The failed inference was to treat the depth of the
left-hand pattern as sufficient to determine the first arrival,
without checking whether that same propagation reaches the receiver
from the other side.

## Reproduction

Python 3, standard library. The simulation evolves absolute phases;
the predictor reads only the initial normalized background. On the
nine-site family it also checks the three terminal deviation layers.

```python
from itertools import product


def select(layer):
    size = len(layer)
    return tuple(
        layer[i - 1] if layer[i - 1] == layer[(i + 1) % size] else value
        for i, value in enumerate(layer)
    )


def arrival(background):
    size = len(background)
    previous = tuple((s - 1) % 3 for s in background)
    current = (1,) + background[1:]  # normalized source phase is zero
    tail = []
    for tick in range(1, 4 * size + 1):
        following = tuple(
            (f + x - p) % 3
            for f, x, p in zip(select(current), current, previous)
        )
        departure = tuple(
            (x - s - tick) % 3 for x, s in zip(following, background)
        )
        tail = (tail + [departure])[-3:]
        if departure[1]:
            return tick, tail
        previous, current = current, following
    raise AssertionError("No arrival within the declared test window")


expected = {9: (7, 0), 10: (18, 0), 11: (41, 1),
            12: (95, 0), 13: (230, 0), 14: (561, 1)}
witnesses = []
for size, expected_counts in expected.items():
    tested = missed = 0
    for middle in product(range(3), repeat=size - 6):
        background = (0, 0, 2, *middle, 2, 1, 0)
        if select(background) != background:
            continue
        first_mismatch = next(
            j for j in range(1, size + 2)
            if background[-j % size] != (j - 1) % 3
        )
        predicted = 4 * (first_mismatch - 1)
        observed, tail = arrival(background)
        tested += 1
        if predicted != observed:
            missed += 1
            witnesses.append(("".join(map(str, background)), predicted, observed))
        if size == 9:
            assert tail == [
                (0,) * size,
                (2,) + (0,) * (size - 1),
                (2, 2) + (0,) * (size - 2),
            ]
    assert (tested, missed) == expected_counts

assert witnesses == [
    ("00210210210", 40, 19),
    ("00210210210210", 52, 25),
]
print("Verified size-by-size counts and both transfer failures.")
```

## Symmetry, physical comparison, and next test

The normalization is invariant under a common phase shift and under
simultaneous reversal of all phases and the source impulse. Reflection
reverses the propagation directions and moves the receiver to site −1.

In ultrasonic pulse-echo ranging, the interpretation of elapsed time
uses a specified round-trip path. Here elapsed time ends at the first
detectable change at a neighboring site, including a change arriving
by the long arc. The observables would have to be matched before any
comparison of inferred speeds. [Ultrasonic pulse-echo measurement, AND90239](https://www.onsemi.com/download/application-notes/pdf/and90239-d.pdf)

The next test is to predict a change at the advancing edge directly
from its two-layer neighborhood. A local continuation or reversal
criterion would explain when the disturbance returns toward the
source and when it reaches the receiver around the ring. The two
counterexamples above are fixed tests for that derivation.
```
