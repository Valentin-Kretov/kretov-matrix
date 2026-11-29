# When can a local observer recover the delay from phase memory?

## Observation fixed before the test

Use the nine-site ring, the advancing backgrounds, and the single
source perturbation from [the first-arrival study](first-arrival-on-ternary-ring.md).
Site 0 emits and site 1 observes. The receiver knows its undisturbed
local rhythm and reads the signed departure from that rhythm.

The target is to distinguish first-arrival delay 1 from delay 4.
The receiver starts recording at its first nonzero departure.
That reading counts as the first symbol. The receiver has no
emission timestamp. We examine two information settings separately:
the source sign is known, or it is hidden.

All signs belong to the ternary cycle. In the code, residues
`0`, `1`, `2` mean `0`, `+`, `−`.

## Known source sign: exactly three readings suffice

For a positive source perturbation, the complete census gives:

| First three receiver readings | Delay | Labeled backgrounds |
|---|---:|---:|
| `− + 0` | 1 | 294 |
| `+ − 0` | 1 | 246 |
| `+ − −` | 1 | 165 |
| `− + +` | 4 | 117 |

The prefix `− +` occurs at both delays, so two readings cannot
always decide. The sets of three-symbol readings are disjoint.
Three are therefore necessary in the worst case and sufficient
in every tested background in these two classes.

For a negative source sign, reverse every sign in the table.
This follows from sign reversal of the update rule and was
verified by enumeration. Operationally, the observer can multiply
each signed reading by the known source sign and use the same table.

The two backgrounds reported in the preceding study illustrate
the bound directly. With the same positive perturbation, background
`102100001` produces `− + 0` at delay 1. Background `002100000`
produces `− + +` at delay 4. Their first distinguishing observation
is the third reading.

## Hidden source sign: an exact infinite counterexample

Fix the same labeled background in both trials: `001100000`.
Change only the sign of the source perturbation.

| Source change | First arrival | Repeating receiver word from arrival |
|---|---:|---|
| `+` | 1 | `+ − − + 0 0 0 0 0 0` |
| `−` | 4 | `+ − − + 0 0 0 0 0 0` |

In each trial the complete pair of deviation layers at arrival
returns ten ticks later. The deviation update is deterministic
and autonomous on this advancing background. The ten-symbol word
therefore repeats indefinitely in both trials. The arrival ticks
also agree modulo three, so the receiver's local background phase
at arrival agrees.

This counterexample remains valid even if the observer is told
the entire initial background. The missing information is the source
sign or another observation capable of distinguishing these histories.
The two global histories are distinct. Their local records coincide.

## Checks and reproduction

The census covered 2,799 advancing backgrounds and both signs.
Exactly 1,410 trials had delay 1 and 234 had delay 4. The three
arrival-aligned readings in all 1,644 selected histories were
cross-checked by direct evolution of the absolute phases and by
evolution of deviations from the background.

The code below reproduces the census using absolute phases and
certifies the ten-tick returns using deviations. Only the first
six ticks are needed for the census: even a delay-4 arrival has
provided its third reading by tick 6.

```python
from collections import Counter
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


def first_word(background, kick):
    previous = tuple((s - 1) % 3 for s in background)
    current = ((background[0] + kick) % 3,) + background[1:]
    word = []
    arrival = None

    for tick in range(1, 7):
        following = tuple(
            (f + x - p) % 3
            for f, x, p in zip(select(current), current, previous)
        )
        previous, current = current, following
        reading = (current[1] - background[1] - tick) % 3
        if arrival is None and reading:
            arrival = tick
        if arrival is not None:
            word.append(reading)
        if len(word) == 3:
            break
    return arrival, tuple(word)


counts = Counter()
for background in product(range(3), repeat=SIZE):
    if select(background) != background:
        continue
    for kick in (1, 2):
        delay, word = first_word(background, kick)
        if delay in (1, 4):
            normalized = tuple(kick * digit % 3 for digit in word)
            counts[kick, delay, normalized] += 1

expected = {
    (1, (2, 1, 0)): 294,
    (1, (1, 2, 0)): 246,
    (1, (1, 2, 2)): 165,
    (4, (2, 1, 1)): 117,
}
for kick in (1, 2):
    actual = {(d, w): n for (k, d, w), n in counts.items() if k == kick}
    assert actual == expected


def deviation_step(background, previous, current):
    local = tuple((s + b) % 3 for s, b in zip(background, current))
    return tuple(
        (f - s + b - a) % 3
        for f, s, b, a in zip(select(local), background, current, previous)
    )


background = tuple(map(int, "001100000"))
period_word = (1, 2, 2, 1, 0, 0, 0, 0, 0, 0)
for kick, arrival in ((1, 1), (2, 4)):
    previous = ZERO
    current = (kick,) + (0,) * (SIZE - 1)
    word = []
    for tick in range(arrival + 11):
        if tick < arrival:
            assert current[1] == 0
        if tick == arrival:
            initial_pair = (previous, current)
        if arrival <= tick < arrival + 10:
            word.append(current[1])
        if tick == arrival + 10:
            assert (previous, current) == initial_pair
            break
        previous, current = current, deviation_step(background, previous, current)
    assert tuple(word) == period_word

print("Verified: three readings suffice and two can coincide.")
print("Verified: hidden source sign permits identical infinite traces.")
```

## Scope and next test

The result concerns one receiver, exact ternary readings, and two
specified delay classes. It makes no assumption about energy and
establishes no new conservation law. A common phase shift leaves
the deviation record unchanged. Sign reversal exchanges the two
signed experiments without changing their delays.

The next test is whether another existing site can supply the
missing information. Keep the source sign hidden, fix the second
receiver before running the comparison, and align both records
to the first receiver's arrival tick. Determine whether the joint
record separates all delay-1 and delay-4 histories, and how many
ticks of joint observation are required. This tests an implication
of the model directly: can a second internal viewpoint resolve
what unlimited memory at one viewpoint cannot?
```
