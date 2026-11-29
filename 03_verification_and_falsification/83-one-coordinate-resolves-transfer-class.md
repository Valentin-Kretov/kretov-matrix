# 83. One selected coordinate resolves the second transfer class

[Two-transfer class identification](./82-two-transfer-class-identification.md)

Let $u$ and $v$ be consecutive nonzero ternary displacements.
The first class $k$ and the endpoint offset $w=u+v$ are known.
The class of a step is its number of nonzero coordinates.

For 42 reachable pairs $(k,w)$, the endpoint admits both an axial
and a corner second step. In each case, the endpoint specifies
one coordinate $j$ for which the first-step trit $u_j$ resolves
the ambiguity.

## Which coordinate to read

The magnitude patterns below are sorted for display. Choose the
axis in the original coordinate system, before sorting.

| First class | Sorted magnitudes of $w$ | Read axis $j$ where | If $u_j=0$ | If $u_j=\pm1$ | Cases | Routes |
|---|---|---|---|---|---:|---:|
| Axial | $(0,1,1)$ | $w_j=0$ | Axial | Corner | 12 | 48 |
| Edge | $(0,0,1)$ | $\lvert w_j\rvert=1$ | Corner | Axial | 6 | 48 |
| Edge | $(0,1,2)$ | $\lvert w_j\rvert=1$ | Corner | Axial | 24 | 72 |
| **Total** | | | | | **42** | **168** |

## Why the rule works

**Axial first step, pattern $(0,1,1)$.** If $u_j=0$ on the
zero-offset axis, the first step supplies one of the two unit
offsets. The second step supplies the other. If $u_j$ is nonzero,
the second step must cancel it and supply both unit offsets.
Its three coordinates are then active.

**Edge first step, pattern $(0,0,1)$.** Read the unique unit-offset
axis. If $u_j=0$, the first step used both zero-offset axes.
The second must cancel both and supply the unit offset.
If $u_j$ is nonzero, the first step supplies the unit offset
and the second cancels the one other active coordinate.

**Edge first step, pattern $(0,1,2)$.** Both steps must use the
magnitude-two axis in the same direction. Read the unit-offset
axis. If $u_j$ is nonzero, the first step has used both its axes.
Only the magnitude-two axis remains active on the second step.
If $u_j=0$, the first step also used the zero-offset axis.
The second must cancel that component, supply the unit offset
and complete the magnitude-two offset.

## Exhaustive check and observation limit

Enumerate all $26^2=676$ ordered step pairs and group them by
$(k,w)$. In each of the 42 ambiguous groups, subdivide its routes
by the selected trit $u_j$. Each occupied subgroup has exactly
one second class. In the other 273 reachable groups, $(k,w)$
already fixes that class.

The need to select the axis is genuine. For an axial first step
and $w=(1,1,0)$, the routes with first steps $(0,1,0)$ and
$(0,0,1)$ have the same first-coordinate trit but different
second classes. Exchanging axes gives a counterexample for
any coordinate chosen in advance.

The result specifies one sufficient coordinate query per ambiguous
endpoint. Implementing it inside the cell requires a record that
still permits that query once the endpoint is known.
