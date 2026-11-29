# 80. Six shell targets that localize a class change at the second core

[All-path reachability under class preservation](./79-reachability-under-class-preserving-transfer.md)

## The two-transfer question

Two cells touch at one vertex. A tagged impulse leaves that vertex
along a corner direction. Exactly one further ternary displacement
takes it to a face center or an edge midpoint of the second cell.
Which targets determine the intermediate site uniquely?

Count transfers from the shared vertex. The first displacement has
three nonzero coordinates. The second may be any of the 26 shell
displacements. Paths may pass through sites outside both cells.
No transfer weights or travel times enter the calculation.

## One orientation gives the full count

Place the first core at $(0,0,0)$, the gate at $G=(1,1,1)$ and
the second core at $C=(2,2,2)$. After one corner displacement from
$G$, every coordinate of the intermediate site $H$ is either 0 or 2.

Write a target as $P=C+t$, where $t$ is its local ternary address.
A face center has one nonzero component of $t$. An edge midpoint
has two. To reach $P$ from $H$ in one more transfer, the following
coordinate choices are necessary and sufficient:

| Target coordinate $P_i$ | Possible intermediate coordinate $H_i$ |
|---:|---|
| 1 | 0 or 2 |
| 2 | 2 |
| 3 | 2 |

Let $m$ count the coordinates of $P$ equal to 1. Equivalently,
$m$ counts the components of $t$ pointing back toward the gate.
The coordinate choices give exactly $2^m$ intermediate sites.
Every choice yields an allowed second displacement: each component
lies in the ternary alphabet, and a face or edge target has at least
one odd coordinate, so it cannot coincide with $H$.

The core $C$ is always one of the candidates. It is the unique
candidate exactly when $m=0$.

## Targets in one vertex contact

| Target | Components toward gate | Targets | Routes per target |
|---|---:|---:|---:|
| Face center | 0 | 3 | 1 |
| Face center | 1 | 3 | 2 |
| Edge midpoint | 0 | 3 | 1 |
| Edge midpoint | 1 | 6 | 2 |
| Edge midpoint | 2 | 3 | 4 |

For example, reaching $P=(3,2,2)$ forces the route
$(1,1,1)\to(2,2,2)\to(3,2,2)$. The core receives a corner
displacement and emits an axial one.

The opposite face center $P=(1,2,2)$ also admits a route through
$(0,2,2)$. Both routes have two transfers. An endpoint reading
there cannot by itself locate the change at the core.

For the far edge midpoint $(3,3,2)$, the sole intermediate site
is again $(2,2,2)$. This time its outgoing displacement is
$(1,1,0)$, so the change at the core is from corner to edge.

## Exhaustive check and scope

Reflecting coordinate axes covers all eight vertex contacts.
For each orientation, enumerate the eight first corner steps
and all 26 second steps. Of the 1,664 ordered step pairs across
the eight orientations, 288 end at a second-cell face center
or edge midpoint. Grouping by orientation and target reproduces
the formula $2^m$ in all $8\times18=144$ cases.

The six unique-route targets identify the site and type of a class
change conditional on a tagged two-transfer response. The route
count assigns no amplitude to that response. A law for emission
from the second core is still needed to predict which of these
targets, if any, actually receive a share.
