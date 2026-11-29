# What one observer can predict from an aligned two-tick record

## One center and two regions of its observed field

There is one observer, with reference site $C$. The labels $A$ and
$B$ identify two regions of the same phase field. Their middle
sites are structural positions used by the coarse-graining rule.
Only $C$ serves as the observer's reference.

The test uses the nine-site periodic ring. Region $A$ contains
sites 0, 1, 2. Region $B$ contains sites 3, 4, 5. Set $C=1$ and
keep this reference fixed. All readings at a given tick refer to
one source snapshot. The calculation assumes access to that snapshot;
it does not assume a second observer or a law of instantaneous
delivery.

## Readout fixed before comparison

Phase arithmetic is modulo three. The selector $F(l,m,r)$ returns
$l$ when $l=r$ and returns $m$ otherwise. Define the two coarse
phases and their readings relative to the single center:

$$
g_A=F(x_0,x_1,x_2),\qquad g_B=F(x_3,x_4,x_5),
$$

$$
a=g_A-x_1,\qquad b=g_B-x_1.
$$

The observer can also retain one internal detail of region $B$:

$$
h=x_4-x_1.
$$

Here $h$ is the relative phase of an ordinary site in the observed
field. The earlier record $(g_A-x_1,g_B-x_4,x_4-x_1)$ equals
$(a,b-h,h)$. It carries exactly the same information as $(a,b,h)$:
either record can be recovered from the other. This identity
explains why the earlier full-record count survives the correction
to a single observer.

Let $p$ and $x$ be the previous and current microscopic layers.
Their successor is

$$
y_i=F(x_{i-1},x_i,x_{i+1})+x_i-p_i.
$$

The target in every comparison is the same signed relation in
the next snapshot:

$$
\Delta'=g_B(y)-g_A(y).
$$

## Results by memory content

The census covers all $3^{18}$ ordered microscopic layer pairs.
Each entry counts observable histories with the indicated number
of possible next values.

| Is $h$ retained in the previous tick? | Is $h$ retained in the current tick? | One value | Two values | Three values |
|---|---|---:|---:|---:|
| No | No | 0 | 0 | 81 |
| Yes | No | 0 | 0 | 243 |
| No | Yes | 0 | 0 | 243 |
| Yes | Yes | 18 | 60 | 651 |

For example, when the full record $(a,b,h)$ is $(+,-,0)$ at both
ticks, the next relative phase must be $+$. Across the complete
domain, retaining $h$ at just one tick never excludes a target
value. This result holds for this readout, target, and update law.
It does not establish that $h$ is the only useful choice of detail.

## Counterexample with identical microscopic past

Set the entire previous layer to zero. In the table, `2` represents
the ternary residue $-1$. Sites are listed from 0 through 8.

| Current microscopic layer | Next microscopic layer | Next relative phase |
|---|---|---|
| `000000000` | `000000000` | `0` |
| `000102100` | `000101200` | `+` |
| `000201100` | `000202200` | `−` |

All three trials also have the same current full record $(0,0,0)$.
In the second trial, region $B$ currently reads `102`. Its three
phases differ, so the selector returns the middle zero. One tick
later the region reads `101` and returns `+`. The third trial
returns `−`. The information loss in this example can therefore
be located in the coarse reading of the present field even when
the complete microscopic past is identical.

## Reproduction

Python 3, standard library. Only the first six previous-layer
sites enter the target and the saved readings. Their remaining
three values are unrestricted. All nine current sites are included
because the update reads neighboring phases across region boundaries.

```python
from collections import Counter, defaultdict
from itertools import product


def select(left, middle, right):
    return left if left == right else middle


def record(x):
    center = x[1]
    return (
        (select(*x[:3]) - center) % 3,
        (select(*x[3:6]) - center) % 3,
        (x[4] - center) % 3,
    )


previous = defaultdict(set)
for layer in product(range(3), repeat=6):
    previous[record(layer)].add(layer)

current = defaultdict(set)
for layer in product(range(3), repeat=9):
    update_terms = tuple(
        (select(layer[i - 1], layer[i], layer[(i + 1) % 9]) + layer[i]) % 3
        for i in range(6)
    )
    current[record(layer)].add(update_terms)

full = {}
for past_key, past_layers in previous.items():
    for now_key, update_terms in current.items():
        targets = set()
        for terms in update_terms:
            for past in past_layers:
                y = tuple((u - p) % 3 for u, p in zip(terms, past))
                targets.add((select(*y[3:6]) - select(*y[:3])) % 3)
            if len(targets) == 3:
                break
        full[past_key, now_key] = targets

expected = {
    (2, 2): (0, 0, 81),
    (3, 2): (0, 0, 243),
    (2, 3): (0, 0, 243),
    (3, 3): (18, 60, 651),
}
for (past_size, now_size), reference in expected.items():
    grouped = defaultdict(set)
    for (past, now), targets in full.items():
        grouped[past[:past_size], now[:now_size]].update(targets)
    counts = Counter(len(targets) for targets in grouped.values())
    result = tuple(counts[n] for n in (1, 2, 3))
    assert result == reference
    print(past_size, now_size, result)

assert full[(1, 2, 0), (1, 2, 0)] == {1}
assert full[(0, 0, 0), (0, 0, 0)] == {0, 1, 2}
```

## Checks, physical scope, and next test

A separate direct enumeration used lookup tables for the two
three-site updates and accumulated the possible targets for all
four memory settings. It reproduced every count in the table.
A common shift of both microscopic layers preserves the readings.
Sign reversal reverses the prediction sets. No energy observable
is specified in this test.

Physical acquisition distinguishes simultaneous sampling from
sequential sampling through a shared converter. The ring calculation
uses a common source tick. A physical comparison must specify how
that snapshot is retained and when each value reaches the center.
[NI, Multiplexed Versus Simultaneous Sampling](https://www.ni.com/docs/en-US/bundle/ni-daqmx/page/multisimulsamp.html)

The next test is to let the single center read region A at one
tick and region B at the next. Compare the resulting record with
the simultaneous snapshot and exhibit the first histories that
the sequential scan merges. This tests what a moving focus can
infer about one moment while the observed medium keeps evolving.
