# Projective incidence among the thirteen ternary axes

[Thirteen axes from one tetrahedron](./THIRTEEN_AXES_FROM_ONE_TETRAHEDRON.md)  
[Three-axis relation](./THREE_AXIS_RELATION.md)

The shell has 26 nonzero coordinate triples. Pairing each triple with
its negative gives 13 axes. Is there a relation that joins every pair
of distinct axes without choosing a positive pole on either one?

## The arithmetic convention

Read the coordinates $-1,0,+1$ as the three elements of $\mathbb F_3$.
In this calculation $1+1=-1$ because the two sides differ by three.
An axis $[u]$ is the pair $\{u,-u\}$. These are exactly the nonzero
multiples of $u$ in this arithmetic.

This convention keeps every shell label distinct. It changes how sums
are evaluated. A sum used below identifies incidence; it does not
specify where a pulse travels in the physical lattice.

## Two axes determine a quartet

Choose two distinct axes $[u]$ and $[v]$. Their representatives are
independent over $\mathbb F_3$: the only nonzero multiples of $u$ are
$u$ and $-u$, and neither represents the other axis.

The nine combinations $au+bv$, for $a,b\in\mathbb F_3$, are therefore
distinct. One is zero. The other eight form four opposite pairs:

$$
[u],\qquad [v],\qquad [u+v],\qquad [u-v].
$$

Reversing either representative preserves the quartet. For example,
replacing $v$ by $-v$ exchanges the last two axes. Any independent
pair within this span generates the same nine vectors, so the original
two axes determine exactly one quartet. A quartet is a projective line.

## Counting the complete structure

There are 78 unordered pairs of axes. Each quartet contains six pairs,
and every pair belongs to exactly one quartet. Thus there are $78/6=13$
quartets.

Fix one axis. Its twelve possible partners occur three at a time in
the quartets containing it. Hence each axis belongs to four quartets.
This count involves all three radial classes without assigning any
transfer weight to them.

## A concrete quartet

Take $u=(1,0,0)$ and $v=(0,1,0)$. Their quartet is

$$
[(1,0,0)],\quad [(0,1,0)],\quad [(1,1,0)],\quad [(1,-1,0)].
$$

These are two face-class axes and the two edge-class diagonals in
their coordinate plane. Either diagonal can be recovered from the
other three members as the missing axis of the same quartet.

## Where modular incidence differs from ordinary geometry

Each nonzero normal $n$ defines a quartet by the condition

$$
n\cdot v=0\pmod 3.
$$

For $n=(1,1,1)$, the quartet contains the three edge axes represented
by $(1,-1,0)$, $(1,0,-1)$, and $(0,1,-1)$. Each has ordinary dot
product zero with $n$. The fourth member is $[n]$ itself, because
$n\cdot n=3$, which vanishes modulo three. In ordinary space $n$
is perpendicular to the plane of the first three axes.

This gives a link to the preceding tetrahedral construction. The
three edge axes of a tetrahedral face and its vertex-normal axis
belong to one projective quartet. Their Euclidean roles remain
distinct: three lie in the face direction plane, and one is normal
to it. Exactly the four body-diagonal axes satisfy
$n\cdot n=0\pmod 3$, since their squared length is three.

## Scope

The result provides an orientation-independent relation on the 13
existing axes. Any proposed correspondence between physical
polarities and this incidence structure would have to reproduce all
13 quartets and the unique quartet through each pair. No physical
interaction, preferred quartet, or assignment of constants follows
from the arithmetic alone.
