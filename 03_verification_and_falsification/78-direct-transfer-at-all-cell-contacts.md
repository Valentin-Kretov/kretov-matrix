# 78. Direct shell transfer at every shared gate

[Transfer across a shared face](./77-transfer-across-a-shared-face.md) ·
[Shared-pole return](./76-shared-pole-return.md)

## Quantity under test

An impulse travels from the first core to a site shared with a second
cell. Call that site the gate. Let $L$ be the fraction of the quantity
arriving at the gate that its first outgoing transfer delivers to
shell sites belonging exclusively to the second cell. Transfer to
the second core and transfer along the shared contact are counted
separately from $L$.

Compare the two rules already defined for an arrival. Full-shell
division assigns equal shares to all 26 outgoing directions.
Class-preserving division assigns equal shares to directions with
the same number of nonzero coordinates as the incoming displacement.

## Exhaustive enumeration

Let $T=\{-1,0,+1\}$ and $S=T^3\setminus\{0\}$, where $0$ denotes
the zero vector. Place the cores at $0$ and $2c$ for each $c\in S$.
The number of nonzero coordinates of $c$ determines whether the
cells meet at a face, an edge or a vertex.

For every $g\in S$ with $g-2c\in S$, use $g$ as the gate.
The incoming displacement from the first core is then $g$.
For each outgoing $v\in S$, the destination $p=g+v$ contributes
to $L$ exactly when both conditions hold:

- $p-2c\in S$, so the destination is on the second shell.
- $p\notin T^3$, so the destination lies outside the first cell.

Write $k(v)$ for the number of nonzero coordinates of $v$.
Under class-preserving division, also require $k(v)=k(g)$.
The corresponding counts of allowed outgoing directions are
6 for axial arrivals, 12 for edge arrivals and 8 for corner arrivals.

| Contact | Gate on first cell | Cases | Full-shell $L$ | Class-preserving $L$ |
|---|---|---:|---:|---:|
| Face | Face center | 6 | $8/26$ | $0/6$ |
| Face | Edge midpoint | 24 | $5/26$ | $2/12$ |
| Face | Corner | 24 | $3/26$ | $0/8$ |
| Edge | Edge midpoint | 12 | $8/26$ | $4/12$ |
| Edge | Corner | 24 | $5/26$ | $0/8$ |
| Vertex | Corner | 8 | $6/26$ | $0/8$ |

Each numerator counts qualifying routes. Each denominator counts
all routes allowed by that rule at the gate. The enumeration covers
$6\cdot9+12\cdot3+8\cdot1=98$ contact and gate combinations,
and tests all $98\cdot26=2548$ candidate routes.

## Why every corner gate has the same restriction

At a corner gate, all three incoming coordinates are nonzero.
Class preservation requires an outgoing step of magnitude one
on every axis.

Consider any axis separately. If $c_i\ne0$, the contact requires
$g_i=c_i$. Of the two possible steps, only $v_i=c_i$ ends inside
the second cell on that axis. It gives $g_i+v_i=2c_i$.
If $c_i=0$, the second cell spans $-1,0,+1$ on that axis.
Starting at $g_i=\pm1$, only $v_i=-g_i$ stays inside, giving
$g_i+v_i=0=2c_i$.

Thus every coordinate of an allowed destination inside the
second cell must equal the corresponding core coordinate.
The unique such destination is $2c$. This proves the three
corner-gate zeros independently of the enumeration.

## The vertex contact isolates the distinction

Take $c=g=(1,1,1)$. A destination inside the second cell requires
each outgoing component to be either $0$ or $+1$. The zero vector
would leave the impulse at the gate. Of the seven remaining routes,
$(1,1,1)$ reaches the second core. The other six reach exclusive
shell sites: three routes have one nonzero component and three
have two.

Full-shell division therefore gives $L=6/26=3/13$.
Class preservation gives $L=0$. A requirement of positive direct
transfer to the second shell at a vertex contact would exclude
class preservation there. Excitation observed only after the
second core responds would leave this direct-transfer question open.
