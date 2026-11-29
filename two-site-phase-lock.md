# Two adjacent sites can isolate a propagation path

## Local theorem

Use the existing ring update, with all phases in the ternary cycle:

$$
x_i(t+1)=F(x_{i-1}(t),x_i(t),x_{i+1}(t))
          +x_i(t)-x_i(t-1).
$$

The selector $F(l,m,r)$ returns $l$ if $l=r$ and returns $m$
otherwise. For any exterior values $L,R$ and any phase $c$,

$$
F(L,c,c)=F(c,c,R)=c.
$$

Suppose two adjacent sites both had phase $p$ at tick $t-1$ and
both have phase $c$ at tick $t$. Each site therefore has next phase
$2c-p$, regardless of either exterior input. The two sites remain
equal and retain the same phase increment $c-p$. Induction gives
their entire trajectory:

$$
x_i(t+m)=x_{i+1}(t+m)=c+m(c-p),\qquad m\geq0.
$$

This proves isolation of the pair from its exterior under the
update rule. For two trials that agree on the pair's initial
two-layer state, any differences elsewhere leave the pair unchanged
between trials. With nearest-neighbor coupling, a disturbance cannot
pass through the pair by this path. On a ring, another path may
remain open.

Equality in one snapshot is insufficient. If the two current phases
are both zero but their previous phases are $0$ and $+1$, their
next phases are $0$ and $-1$. The memory requirement is essential.

## What a previously unaffected site can detect

Work on an advancing background in its co-moving phase frame.
Let $(a,b,c)$ be the background phases at the site ahead, the
candidate receiving site, and the site behind. The background
satisfies $F(a,b,c)=b$. Suppose the candidate has zero departure
in both memory layers, the site ahead still has zero departure,
and the site behind currently has departure $z$.

The candidate's next departure is $F(a,b,c+z)-b$. Thus it first
responds on the next tick exactly when

$$
a=c+z \quad\text{and}\quad a\ne b.
$$

Its signed departure is then $a-b$. This one-tick test was checked
on all 63 admissible local assignments of $(a,b,c,z)$: 12 produced
a response and 51 remained at the background value.

A failed one-tick test does not establish permanent blocking:
the site behind may change again. The two-site theorem gives the
stronger conclusion when its two-layer conditions hold. It still
does not, by itself, specify the time at which a disturbance
elsewhere reverses direction.

## Transfer test on longer rings

Keep the preparation, source, receiver, and normalization from
[the delay-depth study](delay-depth-and-ring-closure.md).
Site 0 is the source and site 1 the receiver. The normalized
background has phases `− + 0 0 0 −` at sites −3 through +2.
The receiver records its first departure by either route.

Let $L$ be the length of the initial match when scanning leftward
from site −1 against `0 + −` repeated. On the long arc, inspect
adjacent pairs whose endpoints both differ from the source. An
equal pair there starts with equal phases in both layers because
the undisturbed background advances uniformly.

The previous size-11 and size-14 counterexamples suggested this
two-branch prediction:

| Initial long arc | Predicted first-arrival tick |
|---|---:|
| Contains an equal pair outside the source | $4L$ |
| Contains no such pair | $2N-3$ |

The expression $2N-3$ comes from the observed long-arc progression:
the first left neighbor responds at tick 1, followed by one new
site every two ticks. Reaching site 1 by that route requires $N-1$
edges. The value $1+2(N-2)$ follows if that progression continues.

Sizes 9 through 14 informed the choice of branches. Sizes 15
through 17 were additional tests. All admissible normalized
backgrounds in the specified family were enumerated.

| Ring size | With an equal pair | Without one | Prediction errors |
|---:|---:|---:|---:|
| 9 | 7 | 0 | 0 |
| 10 | 18 | 0 | 0 |
| 11 | 40 | 1 | 0 |
| 12 | 95 | 0 | 0 |
| 13 | 230 | 0 | 0 |
| 14 | 560 | 1 | 0 |
| 15 | 1,357 | 0 | 0 |
| 16 | 3,269 | 0 | 0 |
| 17 | 7,882 | 1 | 0 |

The size-17 case without an equal pair arrived at tick 31.
No coefficient was adjusted for the additional sizes. The table
is a finite-domain verification of the timing rule. The local
isolation theorem above has a separate proof independent of this
table.

## Reproduction

Python 3, standard library. The generator prunes a partial
background only when it contains a triple that cannot advance
uniformly. The final check also tests the periodic boundary.
An unresolved trial raises an error rather than being counted
as a successful prediction.

```python
def select(layer):
    size = len(layer)
    return tuple(
        layer[i - 1] if layer[i - 1] == layer[(i + 1) % size] else value
        for i, value in enumerate(layer)
    )


def backgrounds(size):
    def extend(prefix):
        if len(prefix) == size - 3:
            layer = prefix + (2, 1, 0)
            if select(layer) == layer:
                yield layer
            return
        for value in range(3):
            if value != prefix[-2] or value == prefix[-1]:
                yield from extend(prefix + (value,))

    yield from extend((0, 0, 2))


def predict(layer):
    size = len(layer)
    has_pair = any(layer[i] == layer[i + 1] for i in range(1, size - 1))
    if not has_pair:
        return False, 2 * size - 3

    first_mismatch = next(
        j for j in range(1, size + 2)
        if layer[(-j) % size] != (j - 1) % 3
    )
    return True, 4 * (first_mismatch - 1)


def first_arrival(layer):
    size = len(layer)
    previous = tuple((value - 1) % 3 for value in layer)
    current = (1,) + layer[1:]
    for tick in range(1, 4 * size + 1):
        following = tuple(
            (f + x - p) % 3
            for f, x, p in zip(select(current), current, previous)
        )
        if (following[1] - layer[1] - tick) % 3:
            return tick
        previous, current = current, following
    raise AssertionError("First arrival unresolved within test window")


for size in range(9, 18):
    with_pair = without_pair = 0
    for layer in backgrounds(size):
        has_pair, expected = predict(layer)
        observed = first_arrival(layer)
        assert observed == expected, (layer, expected, observed)
        if has_pair:
            with_pair += 1
        else:
            without_pair += 1
    print(size, with_pair, without_pair)
```

## Interpretation and next proof target

A common phase shift preserves the equal-pair condition. Reversing
all phase signs preserves isolation and reverses the signed local
response. Reflecting the ring exchanges the two directions. The
conserved quantity established here is the phase increment of the
isolated pair. No energy observable is assumed.

Experimental work on nonlinear electrical chains reports propagation
failure under changes in interelement coupling. The present mechanism
keeps the coupling rule fixed and varies the prepared phase history.
A physical comparison requires controlling those two conditions
independently. [Morfu, Physical Review E 66, 046127](https://doi.org/10.1103/PhysRevE.66.046127)

The next proof target is the two-tick advance on an open long arc:
identify the incident two-layer state reproduced one site farther
along after two updates. Such an induction would explain when
$2N-3$ holds for arbitrary admissible ring size. The equal-pair
theorem resolves blocking; the travel-time theorem remains open.
```
