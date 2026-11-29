# Can one focus recover one moment from two successive readings?

## Fixed protocol

One observer uses site 1 of the nine-site ring as its reference.
Its focus selects region A at tick $t$ and region B at tick $t+1$.
The reference site stays fixed while the selected region changes.

Use the existing selector $F(l,m,r)$, which returns $l$ if $l=r$
and returns $m$ otherwise. For a phase layer $x$, define

$$
g_A(x)=F(x_0,x_1,x_2),\qquad g_B(x)=F(x_3,x_4,x_5).
$$

Let $p,x,y$ be the previous, current, and next layers. The ring
update and the two recorded trits are

$$
y_i=F(x_{i-1},x_i,x_{i+1})+x_i-p_i,\qquad
a=g_A(x)-x_1,\qquad b'=g_B(y)-y_1.
$$

All phase arithmetic is modulo three. The target is fixed at the
first tick:

$$
D=g_B(x)-g_A(x).
$$

Write $b=g_B(x)-x_1$ for the reading the observer would have
obtained by selecting B at the first tick. Then

$$
(b'-a)-D=b'-b.
$$

The error from treating successive readings as simultaneous is
exactly the change in B's center-relative reading during the scan.

## Unrestricted phase memory

For any prescribed current layer $x$ and next layer $y$, a valid
previous layer exists:

$$
p_i=F(x_{i-1},x_i,x_{i+1})+x_i-y_i.
$$

This gives a constructive ambiguity proof. Fix any scan record
$(a,b')$ and any proposed original relation $D$. Choose $x_1=0$
and $x_0=x_2=a$. Give all three B sites the phase $a+D$. This
realizes the required $a$ and $D$. Independently choose $y_1=0$
and give all three B sites in $y$ the phase $b'$. The formula
above supplies the previous layer that realizes this evolution.

Thus every scan record permits all three original relations,
even with the same two reference phases fixed to zero. Knowing
the reference history alone cannot recover the missed reading.

## One-step phase preparation

Now specify the previous layer as $p_i=x_i-1$ at every site.
The current layer remains arbitrary. This preparation fixes the
incoming phase increment; it does not require the next increment
to be the same.

All $3^9=19,683$ current layers were tested. The table gives the
complete set of original relations $D$ compatible with each scan.

| First reading $a$ | Second reading $b'=-$ | Second reading $b'=0$ | Second reading $b'=+$ |
|---|---|---|---|
| $-$ | $\{-\}$ | $\{-,0,+\}$ | $\{+\}$ |
| $0$ | $\{-,0,+\}$ | $\{-,0,+\}$ | $\{-,0,+\}$ |
| $+$ | $\{-\}$ | $\{-,0,+\}$ | $\{+\}$ |

When both readings are nonzero, the exact decoder is $D=b'$.
When either reading is zero, no target value can be excluded.
The rule was identified by exhaustive classification of this
preparation. Its scope is the specified ring and selector.

An independent calculation uses
$u_i=F(x_{i-1},x_i,x_{i+1})$. The preparation gives $y_i=u_i+1$,
so the second reading reduces to $F(u_3,u_4,u_5)-u_1$.
This calculation needs only current sites 0 through 6.
Enumerating their $3^7$ assignments gives the same table; sites
7 and 8 supply a multiplicity of nine in the full-ring census.

The center's own phase advance is $y_1-x_1=a+1$. Recording that
advance adds no information once the first reading is known.

## A concrete ambiguity

Use `2` for the residue `−1`. Each row uses the one-step preparation.
Both center readings and both center phases agree across the rows.

| Current layer $x$ | Next layer $y$ | Scan $(a,b')$ | Center phases $(x_1,y_1)$ | Original $D$ |
|---|---|---|---|---|
| `000000000` | `111111111` | $(0,0)$ | $(0,+)$ | $0$ |
| `000101000` | `111121111` | $(0,0)$ | $(0,+)$ | $+$ |
| `000202000` | `111101111` | $(0,0)$ | $(0,+)$ | $-$ |

## A control with an advancing background

Restrict the same preparation further by requiring $u_i=x_i$ at
every site. Then $y=x+1$. The common phase advance cancels in
every relative reading, so $b'=b$ and the original relation is
exactly $D=b'-a$. All 2,799 admissible advancing layers passed.

Across the larger set of 19,683 prepared layers, direct subtraction
was correct in 14,985 configurations. The signed errors were $+1$
in 2,349 and $-1$ in 2,349. These are configuration counts. They
do not assign physical probabilities to the preparations.

## Reproduction

Python 3, standard library. The two enumerations compute the same
observable using the full update and the reduced local expression.

```python
from collections import Counter, defaultdict
from itertools import product


def select(left, middle, right):
    return left if left == right else middle


def selected(layer, i):
    return select(layer[i - 1], layer[i], layer[(i + 1) % len(layer)])


full = defaultdict(set)
errors = Counter()
advancing = 0

for x in product(range(3), repeat=9):
    p = tuple((v - 1) % 3 for v in x)
    u = tuple(selected(x, i) for i in range(9))
    y = tuple((f + v - old) % 3 for f, v, old in zip(u, x, p))

    a = (select(*x[:3]) - x[1]) % 3
    b_later = (select(*y[3:6]) - y[1]) % 3
    target = (select(*x[3:6]) - select(*x[:3])) % 3
    error = (b_later - a - target) % 3
    full[a, b_later].add(target)
    errors[error] += 1

    if u == x:
        advancing += 1
        assert error == 0

local = defaultdict(set)
for x in product(range(3), repeat=7):
    u1, u3, u4, u5 = (select(*x[i-1:i+2]) for i in (1, 3, 4, 5))
    a = (u1 - x[1]) % 3
    b_later = (select(u3, u4, u5) - u1) % 3
    target = (select(*x[3:6]) - u1) % 3
    local[a, b_later].add(target)

assert full == local
assert len(full) == 9
for (a, b_later), targets in full.items():
    expected = {b_later} if a and b_later else {0, 1, 2}
    assert targets == expected
assert errors == {0: 14985, 1: 2349, 2: 2349}
assert advancing == 2799
print("Verified all scan records by both calculations.")
```

## Scope and next test

A common phase shift preserves the scan and its target. Sign
reversal exchanges the preparations $p=x-1$ and $p=x+1$; both
belong to the unrestricted model. The argument uses no energy
observable or additional conservation law.

Multiplexed physical acquisition introduces a delay between channel
samples. The discrete decoder derived here additionally requires
the specified phase preparation and update rule.
[NI, Engineer's Guide to the Digitization of Analog Signals](https://download.ni.com/evaluation/daq/NI_Engineers_Guide_to_Digitization.pdf)

The next test is to keep one observer and one reading per tick,
then let the focus return to A on the third tick. For each ambiguous
two-reading record, determine whether that return visit excludes
any of the three original relations. This tests whether the
observer's own scan path can recover information about a past
moment without adding another observer or freezing the medium.
```
