# 81. Recovering the active axes of the second transfer

[Localizing a class change at the second core](./80-localizing-a-class-change-at-the-second-core.md)

## What an endpoint determines

Use the first core as coordinate origin. Two cells meet at a vertex
$G$, with each component of $G$ equal to $-1$ or $+1$.
Follow exactly two transfers from this gate. The first displacement
$u$ is a corner step. The second displacement $v$ is any of the
26 nonzero ternary triples. Write

$$
H=G+u,\qquad P=H+v.
$$

Every coordinate of $H$ is even, since it is the sum of two signs.
For each axis $i$, the endpoint therefore satisfies

$$
P_i\text{ is odd}\quad\Longleftrightarrow\quad v_i\in\{-1,+1\}.
$$

Thus the odd coordinates of $P$ identify the active axes of $v$.
One such coordinate gives an axial step, two give an edge step,
and three give a corner step. This holds for every route to $P$,
including routes that leave both cells. The result uses the zero
component of a ternary displacement explicitly.

For example, take $G=(1,1,1)$ and $P=(1,2,2)$. The intermediate
site can be $(0,2,2)$ or $(2,2,2)$. The two final displacements
are $(+1,0,0)$ and $(-1,0,0)$. The endpoint fixes the active axis
while leaving its sign undetermined.

## Counts for the entire two-transfer record

Take $G=(1,1,1)$. On each axis $H_i$ is 0 or 2. An inactive axis
therefore gives two possible endpoint coordinates, 0 and 2.
An active axis gives three, $-1$, $1$ and $3$. The value 1 admits
two possible intermediate coordinates. The other values each
admit one.

For a final step with $k$ active axes, the number of endpoints is
$\binom{3}{k}3^k2^{3-k}$. An endpoint has a unique route precisely
when none of its active coordinates equals 1. Reflections give
the same counts for every gate orientation.

| Final step | Distinct endpoints | Ordered routes | Unique-route endpoints |
|---|---:|---:|---:|
| Axial | 36 | 48 | 24 |
| Edge | 54 | 96 | 24 |
| Corner | 27 | 64 | 8 |
| **Total** | **117** | **208** | **56** |

Of the 117 endpoints, 61 admit multiple routes. Every one of those
61 still identifies the active axes of its final step. Enumeration
over eight gates, eight first steps and 26 second steps verified
the axis identity on all 1,664 ordered routes.

## Recovering transferred shares

Suppose $M(P)$ records the additive quantity from the tagged impulse
collected at endpoint $P$ after exactly two transfers from $G$.
Let $A(P)$ be the set of axes on which $P_i$ is odd. For any
nonempty axis set $J$, the total quantity whose final step used
exactly those axes is

$$
Q_J=\sum_{P:\,A(P)=J} M(P).
$$

Every contribution to a given endpoint belongs to the same axis
set, so this sum remains exact when several routes end together.
Summing $Q_J$ over sets of size one, two or three gives the three
class totals. The route counts in the table assign no weights.

A complete endpoint record is needed for complete totals.
A record confined to the second shell gives the corresponding
totals delivered to that shell. Either inference requires that
the initial corner step and the two-transfer origin of the
recorded quantity be established.
