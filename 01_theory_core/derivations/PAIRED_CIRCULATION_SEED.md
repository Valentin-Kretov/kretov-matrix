# A Symmetric Two-Pulse Seed for Opposite Triangle Circuits

[Oblique collision triangle](./OBLIQUE_COLLISION_TRIANGLE.md) · [Two-link closure](./TWO_LINK_MEMORY_AND_TRIANGLE_CLOSURE.md) · [Capture and reversibility](./CAPTURE_AND_REVERSIBILITY.md)

Let two pulses arrive simultaneously at $x$ along edge-class displacements $u$ and $v$, with $u\cdot v=1$. Their previous sites are $A=x-u$ and $B=x-v$. These three sites form an equilateral lattice triangle. Can both pulses enter its two directed circuits while preserving the symmetry that exchanges the inputs?

## 1. A candidate collision rule

For this preparation, consider the following conditional rule. The portion arriving along $u$ leaves along $-v$, and the portion arriving along $v$ leaves along $-u$. Each portion retains its quantity and its own last displacement. The names $u$ and $v$ serve only to trace the paths; exchanging the names leaves the assignment unchanged.

This cross-routing rule uses the two occupied input links and introduces no numerical weight. For every cubic symmetry $g$, rotating or reflecting the inputs changes the prescribed output of the first path from $-v$ to $-gv=g(-v)$, and likewise for the second. The rule therefore respects the full cubic symmetry. Geometry alone does not select it over other symmetric responses, including retracing each pulse's own incoming link.

## 2. The first transition supplies the required memory

Follow the portion that entered along $u$. Its first outgoing displacement is $-v$, so at $B$ its two most recent displacements are $(u,-v)$. They satisfy

$$
u\cdot(-v)=-1.
$$

The two-link closure rule now prescribes $-(u-v)=v-u$, the link from $B$ to $A$. At $A$ the same rule gives the closing link $u$ back to $x$. Exchanging $u$ and $v$ yields the opposite circuit.

| Portion identified by its arrival | Route after the collision | Three outgoing displacements | Displacement sum |
|---|---|---|---|
| Along $u$ | $x\to B\to A\to x$ | $-v,\ v-u,\ u$ | $0$ |
| Along $v$ | $x\to A\to B\to x$ | $-u,\ u-v,\ v$ | $0$ |

Every listed displacement has squared length two. With common speed $c$, axial spacing $\ell$, and immediate transmission, both portions return after $3\sqrt{2}\,\ell/c$.

This calculation assumes that transfer occurs between lattice sites and that opposite traversals of the shared edge $AB$ can pass independently. If the model also allows interactions inside a link, the two portions meet halfway along $AB$ under the stated timing law. Their response there must then be specified before either return can be inferred.

## 3. What happens at the second collision?

On returning to $x$, the first portion has the ordered memory $(v-u,u)$ and the second has $(u-v,v)$. Applying two-link closure to each gives

$$
-\bigl((v-u)+u\bigr)=-v,\qquad
-\bigl((u-v)+v\bigr)=-u.
$$

These are exactly the outputs prescribed by cross-routing at the simultaneous arrival. Thus the collision rule and the orbit rule agree on the outgoing displacements when the pair returns. If the quantities are preserved and the sites retain no additional state that changes their response, both circuits can repeat.

The first return restores the incoming directions. It need not restore the pulses' **pre-collision memories**. Exact recurrence of the directed pair can be checked from the first return to the second. If a formation rule overwrites earlier histories, the full-state reversibility question still requires an account of those histories.

## 4. A measurement that distinguishes paired circulation from reflection

With equal incoming quantities $q$, both cross-routing and ordinary retracing send $q$ toward $A$ and $q$ toward $B$ in the first outgoing transfer. A detector measuring only those two totals cannot distinguish the mechanisms.

A direction-resolved record can. Under cross-routing, the portion that arrived **from $A$** goes **toward $B$**. Under retracing, the same portion goes back toward $A$. In a simulation, attach a passive source label that has no effect on the update. Record its destination after the collision and its ordered path through the first return.

Each completed circuit carries quantity $q$ in its own orientation. The signed transfer summed over the three links is $+3q$ for one path and $-3q$ for the other. Their net oriented current vanishes even though both path records contain a full circuit. For equal pulses, zero net current alone cannot establish whether circulation occurred.

This construction supplies an explicit route from two incoming links to two opposed circuits. It establishes conditional existence for one collision geometry. Deriving the collision response, testing stability under perturbations, and connecting a recurring pair to an inertial observable remain separate tasks.
