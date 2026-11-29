# First arrival and permanent silence on a ternary ring

## Observable and scope

Use the nine-site periodic ring and the two-layer update rule from
[the cycle-age test](ternary-cycle-and-sample-age.md). Number the
sites from 0 to 8. The source is site 0 and the receiver is site 1.

Fix the readout before running the test. At tick zero, change only
the current source trit by $k\in\{-1,+1\}$. Keep the previous layer
unchanged. At each following tick the receiver compares its phase
with the phase it would have on the specified advancing background.
The first nonzero signed difference is the arrival. A receiver can
implement this comparison if it knows its initial background phase,
tracks the advancing rhythm, and retains that reference.

This observable measures the first detectable effect of a local
change. The update rule supplies no packet identity or prescribed
route. An effect may propagate around either side of the ring.

## Existing dynamics and exact stopping rule

Let $s$ be any of the 2,799 labeled backgrounds that advance by one
trit per tick. Its undisturbed phase at site $i$ and tick $t$ is
$s_i+t$. Let $b_i(t)$ be the signed difference between the disturbed
phase and that background. All arithmetic is modulo three.

The existing selector $F(l,c,r)$ returns $l$ when $l=r$ and
returns $c$ otherwise. It commutes with a common phase shift.
Substitution into the original update gives the autonomous recurrence

$$
b_i(t+1)=F(s_{i-1}+b_{i-1}(t),\ s_i+b_i(t),\
           s_{i+1}+b_{i+1}(t))-s_i+b_i(t)-b_i(t-1).
$$

Initialize $b(-1)=0$ and $b(0)=k e_0$, where $e_0$ selects the source.
If the receiver ever has $b_1(t)\ne0$, record the first such tick.
If the complete pair $(b(t-1),b(t))$ returns to its initial value
first, every subsequent receiver reading repeats. This certifies
permanent silence at site 1 for that trial, even if other sites
continue to change.

The two-layer map is reversible: its equation can be solved for
$b(t-1)$ from $b(t)$ and $b(t+1)$. Its finite state space therefore
guarantees eventual return to the initial pair if no arrival occurs.
No maximum waiting time is required.

## Complete classification

Both signs were tested on every advancing background. Counts refer
to labeled configurations and carry no assumed physical probability.

| First detectable tick at site 1 | Trials |
|---|---:|
| 1 | 1,410 |
| 2 | 1,080 |
| 4 | 234 |
| 8 | 54 |
| 12 | 18 |
| 16 | 12 |
| 20 | 6 |
| 24 | 6 |
| Permanently silent | 2,778 |
| **Total** | **5,598** |

The longest return needed to certify silence was 1,640 ticks.
Consequently, the maximum observed arrival of 24 ticks is an exact
maximum for this family. It is not a proposed universal speed limit.

## Two histories the first-arrival reading cannot distinguish

In the table, strings list sites 0 through 8 in order; `2` denotes
the residue $-1$. The phase at receiver site 1 starts at zero in
both backgrounds. The injected source change is $+1$ in both cases.

| Background | Arrival tick | Background phase at arrival | Signed response |
|---|---:|---:|---:|
| `102100001` | 1 | $+1$ | $-1$ |
| `002100000` | 4 | $+1$ | $-1$ |

The receiver's actual phase at first detection is therefore zero in
both trials. If it knows the injection tick and counts elapsed ticks,
it can distinguish the trials. If it has only the local first-arrival
sign and cycle phase, both records are identical. Whether a longer
local record resolves the ambiguity remains a separate question.

## Independent checks and symmetries

Two implementations were used: direct evolution of the original
phases and evolution of the deviations above. They gave the same
first-arrival counts through tick 40. The deviation calculation
then followed every remaining trial to an exact two-layer return.

A common phase shift changes neither the deviations nor the arrival
time. Reversing every phase and the injected sign reverses the
response sign and preserves the arrival time. Ring reflection
exchanges the two neighboring receivers. Reversibility preserves
the information in the complete microscopic state; an individual
receiver can nevertheless remain silent.

## Reproduction

Python 3, standard library. This calculation stops on detection or
exact return. It checks both the classification and the two witness
histories.

```python
from collections import Counter
from itertools import product

SIZE = 9
ZERO = (0,) * SIZE


def select(left, center, right):
    return left if left == right else center


def selected_layer(layer):
    return tuple(
        select(layer[i - 1], layer[i], layer[(i + 1) % SIZE])
        for i in range(SIZE)
    )


def observe(background, kick):
    initial = (kick,) + (0,) * (SIZE - 1)
    previous, current = ZERO, initial
    tick = 0

    while True:
        local = tuple((s + b) % 3 for s, b in zip(background, current))
        selected = selected_layer(local)
        following = tuple(
            (f - s + b - a) % 3
            for f, s, b, a in zip(selected, background, current, previous)
        )
        previous, current = current, following
        tick += 1
        if current[1]:
            return tick, current[1], 0
        if (previous, current) == (ZERO, initial):
            return 0, 0, tick


arrivals = Counter()
longest_return = 0
for background in product(range(3), repeat=SIZE):
    if selected_layer(background) != background:
        continue
    for kick in (1, 2):
        arrival, sign, period = observe(background, kick)
        arrivals[arrival] += 1
        longest_return = max(longest_return, period)

assert arrivals == {
    0: 2778, 1: 1410, 2: 1080, 4: 234, 8: 54,
    12: 18, 16: 12, 20: 6, 24: 6,
}
assert longest_return == 1640

for pattern, expected_tick in (("102100001", 1), ("002100000", 4)):
    background = tuple(map(int, pattern))
    assert observe(background, 1)[:2] == (expected_tick, 2)

print("First arrivals (0 means permanently silent):", sorted(arrivals.items()))
print("Longest silence certificate:", longest_return)
```

## Next question

Keep the same receiver and the same update rule. Compare the complete
signed receiver traces after first arrival for the trials with delays
1 and 4. Find the shortest observation window that distinguishes
their delay classes, or exhibit two traces that remain identical
through a joint recurrence. This tests whether local phase memory
can recover timing information that a single arrival reading loses.

For comparison, a GNSS receiver estimates delay by correlating a
received code with a local replica. Applying that measurement idea
to this ring would require an identifiable reference sequence and
a stated readout procedure. [ESA Navipedia, GNSS Basic Observables](https://gssc.esa.int/navipedia/index.php/GNSS_Basic_Observables)
```
