# Why a second receiver cannot always identify the emission tick

## Readout fixed before the test

Use the nine-site ring and the advancing backgrounds from the
[first-arrival study](first-arrival-on-ternary-ring.md). Site 0
receives a signed perturbation at tick zero. Its sign is hidden
from the receivers. Site 1 is the primary receiver. Site 8 is fixed
as the second receiver because reflection about the source exchanges
sites 1 and 8.

Both receivers record signed departures from their undisturbed
backgrounds. Align their records to the first nonzero reading at
site 1. The target is to distinguish delays 1 and 4. The receivers
have no emission timestamp, source-sign record, or observations
from before the aligned record begins.

## Result for the two receivers

All 1,644 histories in the two delay classes were compared.
For a 24-tick window, the 1,410 delay-1 histories produced 170
distinct joint records. The 234 delay-4 histories produced 28.
Every one of those 28 records also occurred at delay 1.

A finite common prefix would leave open the possibility of later
separation. The full-state test below settles that question for
every delay-4 history.

## Three ticks reproduce an opposite injection

Write $b(t)$ for the nine signed phase departures from the advancing
background. Let $e_0$ denote a unit departure at the source alone.
The full deviation state is the ordered pair $(b(t-1),b(t))$.
A source perturbation of sign $k$ starts in state $(0,k e_0)$.

For every delay-4 trial in the census, direct evaluation gave:

| Tick | Previous deviation layer | Current deviation layer |
|---:|---|---|
| 0 | $0$ | $k e_0$ |
| 1 | $k e_0$ | $k e_0$ |
| 2 | $k e_0$ | $0$ |
| 3 | $0$ | $-k e_0$ |

The zero current layer at tick 2 is instructive. Every site then
shows its undisturbed phase, but the previous layer still contains
the source perturbation. At the next update, the memory term enters
with a minus sign and produces the opposite source departure.

The background itself returns after three ticks. Consequently the
**absolute** pair of phase layers at tick 3 is also identical to
the tick-0 pair of the opposite-sign trial on the same background.
All 234 opposite-sign counterparts had delay 1.

Iteration from equal states now gives, for every site and every
$n\geq0$,

$$
b_{\mathrm{delay}\,4}(3+n)=b_{\mathrm{delay}\,1}(n).
$$

At $n=1$ both aligned arrival records begin. They agree forever
at every site. There is no observation-window length, finite or
infinite, that separates these matched trials under the fixed
readout.

## Why this is compatible with reversibility

Given a full state and a specified number of backward steps, the
update has a unique predecessor at that distance. The two trials
select different starting points on the same orbit. The missing
datum is which starting point was designated as the external
perturbation event. A retained source-sign record supplies that
datum for the two delay classes examined here.

The rule respects global phase shifts. Reversing all phase signs
also reverses the injection and all signed departures. Reflection
exchanges the receiver sites. No energy observable is specified in
this experiment, so it establishes no energy conservation law.

## Reproduction

Python 3, standard library. The census below uses absolute phase
layers. It checks the intermediate relative layers and then tests
equality of the absolute states, including memory. The residues
`0`, `1`, and `2` represent `0`, `+`, and `−`.

```python
from itertools import product

SIZE = 9
ZERO = (0,) * SIZE


def select(layer):
    result = []
    for i, center in enumerate(layer):
        left = layer[i - 1]
        right = layer[(i + 1) % SIZE]
        result.append(left if left == right else center)
    return tuple(result)


def states(background, kick, last_tick):
    previous = tuple((s - 1) % 3 for s in background)
    current = ((background[0] + kick) % 3,) + background[1:]
    yield previous, current
    for _ in range(last_tick):
        following = tuple(
            (f + x - p) % 3
            for f, x, p in zip(select(current), current, previous)
        )
        previous, current = current, following
        yield previous, current


def deviations(layer, background, tick):
    return tuple((x - s - tick) % 3 for x, s in zip(layer, background))


counts = {1: 0, 4: 0}
records = {1: set(), 4: set()}
matched = 0

for background in product(range(3), repeat=SIZE):
    if select(background) != background:
        continue
    for kick in (1, 2):
        history = list(states(background, kick, 27))
        layers = [
            deviations(current, background, tick)
            for tick, (_, current) in enumerate(history)
        ]
        arrival = next((t for t in range(1, 5) if layers[t][1]), None)
        if arrival not in counts:
            continue

        counts[arrival] += 1
        records[arrival].add(tuple(
            (layer[1], layer[8]) for layer in layers[arrival:arrival + 24]
        ))

        if arrival == 4:
            opposite = list(states(background, -kick, 1))
            assert layers[1] == layers[0]
            assert layers[2] == ZERO
            assert history[3] == opposite[0]
            assert history[4] == opposite[1]
            assert deviations(opposite[1][1], background, 1)[1] != 0
            matched += 1

assert counts == {1: 1410, 4: 234}
assert matched == 234
assert len(records[1]) == 170 and len(records[4]) == 28
assert records[4] <= records[1]
print("All 234 delayed trials have an exact opposite-sign counterpart.")
```

## Next question

The return to an opposite injection is a local mechanism with a
testable intermediate condition: after one tick the departure is
still confined to the source and retains its sign. The next step
is to derive exactly which initial neighborhoods produce that
condition, and whether it suffices for a delay-4 arrival or can
also lead to longer delays or permanent silence. This would turn
the observed classification into a prediction made directly from
the state before emission.
```
