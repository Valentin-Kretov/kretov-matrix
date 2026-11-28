# Cubic Symmetry and the Choice of a Triangle Turn

[Retention on an oriented triangle](./TRIANGLE_CIRCULATION_GAIN.md) · [Directional memory test](../../03_verification_and_falsification/DIRECTIONAL_MEMORY_TEST.md) · [Cell axioms](../AXIOMS_AND_POSTULATES.md)

An incoming displacement identifies the link by which a pulse reached a site. How precisely can that information select the next link? For an equilateral shell triangle, the ternary coordinates give a sharp upper bound on the fraction sent through a specified turn.

## 1. Assumptions on the local response

Let $K(v\mid u)$ be the fraction sent along displacement $v$ after arrival along $u$. The fractions are nonnegative and sum to one over the 26 outgoing displacements. Assume that the incoming displacement supplies all directional information available to the node and that the response respects the full symmetry of the cube:

$$
K(gv\mid gu)=K(v\mid u)
$$

for every permutation and sign change of the three coordinate axes. This condition includes reflections. It is a hypothesis about the local response. The cubic shape of the neighborhood alone does not establish it.

Under this condition, any symmetry that leaves $u$ fixed must give equal shares to the outgoing directions it exchanges.

## 2. Four continuations for one specified turn

Take the incoming edge-class displacement $u=(-1,1,0)$. For the equilateral route considered previously, the required next displacement is $v=(0,-1,1)$. It satisfies

$$
u\cdot v=-1,\qquad |u|^2=|v|^2=2.
$$

Here $u$ and $v$ are successive travel directions. The closing displacement is $-u-v$, whose squared length is also $2$. The following table lists every edge-class continuation that closes such an equilateral triangle in one further step.

| Next displacement $v$ | $u\cdot v$ | Closing displacement $-u-v$ |
|---|---:|---|
| $(0,-1,1)$ | $-1$ | $(1,0,-1)$ |
| $(0,-1,-1)$ | $-1$ | $(1,0,1)$ |
| $(1,0,1)$ | $-1$ | $(0,-1,-1)$ |
| $(1,0,-1)$ | $-1$ | $(0,-1,1)$ |

To see why the list is complete, write $u\cdot v=-v_x+v_y=-1$. The allowed pairs $(v_x,v_y)$ are $(0,-1)$ and $(1,0)$. The edge-class condition then forces $v_z=+1$ or $-1$.

Two symmetries suffice to exchange all four possibilities. Reflection of the $z$ coordinate exchanges the two signs of $v_z$. The transformation $(x,y,z)\mapsto(-y,-x,z)$ exchanges the two allowed coordinate pairs. Both transformations leave $u$ fixed. The local response must therefore assign the same share to all four continuations.

## 3. Sharp bound for one circuit

Let $p$ be the share of any one of these four turns. Conservation gives $4p\leq1$, so $p\leq1/4$. Every turn of the equilateral triangle has the same geometry. Applying the bound to the three successive turns gives

$$
G_{\triangle}\leq
\frac14\cdot\frac14\cdot\frac14
=\frac1{64}.
$$

The bound is attainable within the stated response class. For every edge-class arrival, distribute the incoming quantity equally among the four edge directions with $u\cdot v=-1$. For face- and vertex-class arrivals, distribute it equally among all 26 directions. This complete rule respects the specified cubic symmetries and attains $1/64$ on the chosen circuit. Its role here is to prove sharpness. No physical selection rule is inferred from that construction.

The bound concerns the portion following one ordered route from a specified incoming direction. A detector that collects returns from several triangles measures a different quantity.

## 4. What a vortex mechanism must distinguish

Perfect retention on one oriented triangle requires the local state to distinguish the selected turn from the other three in the table, or requires a transfer law outside the assumptions of Section 1. For example, a state carrying information about an earlier link could distinguish a plane even when the update law retains cubic symmetry. The manuscript would still need to specify how that information is stored, updated, and recovered after a circuit.

For a simulation, prepare an edge-class arrival at equivalent sites and retain the four outgoing readings separately. Under matched preparations satisfying Section 1, their shares must agree and each must be at most $1/4$. A reproducible difference identifies directional information or a broken symmetry omitted from that description. Testing a vortex distributed over several paths requires tracking the recurrence of its full state.
