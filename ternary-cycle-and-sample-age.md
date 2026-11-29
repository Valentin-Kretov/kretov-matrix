# What a three-tick cycle tells an observer about sample age

## Measurement fixed before the test

A sample carries the phase pattern present at emission. The observer
may use every site on the ring and the previous phase at every site.
The target is the age of the sample at reception, measured in ticks.
No emission timestamp or cycle counter is included.

The test uses the existing nine-site periodic ring rule. It addresses
the information carried by that rule's states. It does not assume a
particular transport law for the 27-site cell.

## Existing update rule

Write $x_i(t)$ for the phase at site $i$, with arithmetic modulo three.
The two consecutive layers at $t-1$ and $t$ form the dynamical state.

$$
F(a,b,c)=
\begin{cases}
a,&a=c,\\
b,&a\ne c,
\end{cases}
$$

$$
x_i(t+1)=F(x_{i-1}(t),x_i(t),x_{i+1}(t))
          +x_i(t)-x_i(t-1).
$$

The neighborhood rule is symmetric under reversal of the ring.
Adding one common phase to both input layers adds that phase
to the output layer. Reversing every phase sign reverses the output.
Thus neither the choice of phase origin nor the orientation of the
ring determines the recurrence below.

## A family with exact period three

Take a layer $s$ and initialize the previous layer to $s-1$.
Ask when the rule itself produces $s+1$ as the next layer.
Substitution gives a local condition at every site:

$$
F(s_{i-1},s_i,s_{i+1})=s_i.
$$

This excludes exactly a site whose two neighbors agree with each
other and differ from the site. The condition is preserved by a
common phase advance. Induction now gives

$$
x_i(t)=s_i+t \pmod 3
$$

when $s$ is the layer at $t=0$. Every site advances at every tick.
All pairwise phase differences are conserved along these trajectories.
After three ticks both layers of the dynamical state return exactly.
This conservation result is specific to the stated family.

For a concrete example, take the spatial pattern
`0 + − 0 + − 0 + −`. Each site has two different neighbors.
The phases advance while the relative spatial pattern remains fixed.

## Enumeration and independent count

All $3^9=19,683$ possible starting layers were tested with the
specified previous layer. The three-tick recurrence was checked
by direct execution of the update rule.

| Distinct phases present in the starting layer | Qualifying layers |
|---|---:|
| One | 3 |
| Two | 216 |
| Three | 2,580 |
| **Total** | **2,799** |

Three successive starting layers describe the same orbit. Thus
the count gives **933 period-three orbits**, including **932 with
a nonuniform spatial pattern**. Sites are labeled; rotations of the
ring are not identified. The count covers the advancing family
specified above. Other initial histories may have other orbits.

For an independent calculation, form a matrix $A$ on the nine
ordered phase pairs. Allow a transition $(a,b)\to(b,c)$ precisely
when $a\ne c$ or $a=b$. A closed walk of nine steps corresponds
to one admissible labeled ring layer. The resulting count is
$\operatorname{tr}(A^9)=2799$.

## Exact age criterion

On one of these orbits, samples emitted three ticks apart carry the
same complete dynamical state. Even comparing a longer sequence
of source states cannot identify the cycle number: the entire
sequence repeats after the same shift.

Suppose the receiver knows the present cycle phase, can read the
emitted cycle phase in the same convention, and knows the set $D$
of admissible integer delays. The observed phase difference gives
the delay modulo three. Exact age recovery from this information
is possible for every allowed delay **if and only if** the members
of $D$ have distinct residues modulo three.

For example, delays in $\{1,2,3\}$ are distinguishable. Delays in
$\{1,4\}$ are ambiguous even though only two ages are possible.
If the observer can read only simultaneous differences between
sites, those differences are constant on this family; even the
residue of the age is then unavailable.

The ambiguity concerns the identity of an emission event. If the
only target is the phase value, an older sample from the same
orbit can still give exactly the correct value.

## Reproduction

Python 3, standard library. The code uses `2` for the trit `−1`.

```python
from collections import Counter
from itertools import product

phases = range(3)
size = 9


def advance(previous, current):
    result = []
    for i, center in enumerate(current):
        left = current[i - 1]
        right = current[(i + 1) % size]
        selected = left if left == right else center
        result.append((selected + center - previous[i]) % 3)
    return tuple(result)


def shift(layer, offset):
    return tuple((value + offset) % 3 for value in layer)


counts = Counter()
for layer in product(phases, repeat=size):
    previous = shift(layer, -1)
    first = advance(previous, layer)
    if first != shift(layer, 1):
        continue
    second = advance(layer, first)
    third = advance(first, second)
    assert (second, third) == (previous, layer)
    counts[len(set(layer))] += 1

# Independently count closed walks on the nine ordered phase pairs.
pairs = list(product(phases, repeat=2))
closed_walks = 0
for start in pairs:
    paths = Counter({start: 1})
    for _ in range(size):
        extended = Counter()
        for (a, b), count in paths.items():
            for c in phases:
                if a != c or a == b:
                    extended[b, c] += count
        paths = extended
    closed_walks += paths[start]

assert counts == {1: 3, 2: 216, 3: 2580}
assert closed_walks == sum(counts.values()) == 2799
print("Qualifying layers:", dict(sorted(counts.items())))
print("Period-three orbits:", closed_walks // 3)
```

## Physical comparison and next test

GPS C/A-code reception provides a documented example of the same
measurement issue: repeated code phase leaves an integer number
of code periods unresolved. The physical observable is radio-code
delay. The ring observable is discrete phase age. No conversion
between a model tick and a millisecond has been established.
[GPS code-phase ambiguity and pseudorange recovery, NASA Technical Reports Server](https://ntrs.nasa.gov/api/citations/20020060774/downloads/20020060774.pdf)

The next test is to derive the admissible delays from an explicit
local delivery rule. In particular, check whether the same labeled
channel can deliver indistinguishable samples at ages $d$ and $d+3$.
A lower bound on propagation time alone cannot settle that question.
```
