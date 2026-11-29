# 82. Identifying the second transfer from its endpoint

[Second-transfer axes after a corner step](./81-second-transfer-axes-from-the-endpoint.md)

## What the endpoint always determines

Let $u$ and $v$ be two successive nonzero ternary displacements.
Each component belongs to $\{-1,0,+1\}$. The observed displacement
from the starting site is $w=u+v$. Only the class $k$ of $u$ is
given. Write $l$ for the unknown class of $v$. A class is the
number of active axes: one for axial, two for edge, three for corner.

Let $s$ count the components of $w$ with absolute value one.
On each of these axes, exactly one of the two steps was active.
On every other axis, the steps contributed either zero or two
active components. Consequently,

$$
k+l\equiv s\pmod 2.
$$

Thus if $s-k$ is even, the final class is exactly two: the second
transfer was an edge step. If $s-k$ is odd, the remaining classes
are one and three. The endpoint can often distinguish those too.

This counting identity follows from the signed ternary moves,
including cancellation of opposite components on the same axis.

## Exact count for each candidate class

For the observed $w$, count its coordinates by magnitude:

- $m$ coordinates have magnitude two. Both steps used each such
  axis with the sign fixed by $w$.
- $s$ coordinates have magnitude one. Exactly one step used each
  such axis with the sign fixed by $w$.
- $z=3-m-s$ coordinates are zero. Each such axis was either unused
  or used twice with opposite signs.

Let $t$ count the zero coordinates on which the two moves canceled.
The first step must then use $x=k-m-t$ of the magnitude-one axes.
For every integer $0\le t\le z$ with $0\le x\le s$, the resulting
second class and number of ordered routes are

$$
l=m+(s-x)+t,\qquad
N=\binom{z}{t}2^t\binom{s}{x}.
$$

Discard $l=0$, since every transfer is a nonzero displacement.
The factor $2^t$ counts the sign choices on the canceled axes.
These are counts of admissible routes. Their physical weights
remain unspecified.

## Exhaustive two-transfer check

For each first class, enumerate every allowed $u$ and every nonzero
$v$. Group by $w=u+v$ and compare route counts for each final class
with the formula above. The counts agree for all 676 ordered routes.
The table counts distinct endpoints for each given first class.

| First class | Axial only | Edge only | Corner only | Axial or corner | Reachable |
|---|---:|---:|---:|---:|---:|
| Axial | 7 | 38 | 24 | 12 | 81 |
| Edge | 8 | 55 | 24 | 30 | 117 |
| Corner | 36 | 54 | 27 | 0 | 117 |
| **Total across first classes** | **51** | **147** | **75** | **42** | **315** |

For a concrete ambiguity, take an axial first step and observe
$w=(1,1,0)$. Both decompositions are admissible:

$$
(1,0,0)+(0,1,0)=(1,1,0),
$$

$$
(0,0,1)+(1,1,-1)=(1,1,0).
$$

The second step is axial in the first route and corner in the
second. The zero in the final coordinate hides a cancellation.
This is the information an internal record would have to resolve.

## Consequence for an additive endpoint record

Let $M_k(w)$ be the tagged quantity collected at endpoint offset
$w$ after exactly two transfers with known first class $k$.
With complete collection, the amount carried by an edge-class
second step is determined exactly:

$$
Q_{k,\mathrm{edge}}
=\sum_{w:\,s(w)-k\ \mathrm{even}} M_k(w).
$$

The axial-only and corner-only records likewise give the amounts
uniquely attributable to those classes. Their remaining combined
amount is exactly the sum over the ambiguous endpoints. Separating
that amount requires another observable or a derived routing law.
