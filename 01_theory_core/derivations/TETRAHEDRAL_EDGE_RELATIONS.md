# Face cycles and vertex stars in the ternary shell

[Three-axis relation](./THREE_AXIS_RELATION.md)  
[Exhaustive closure check](../../03_verification_and_falsification/THREE_AXIS_CLOSURE_CHECK.md)

Why do the eight equiangular triples of edge-class axes split into
four planar triples and four spatial triples? The answer follows from
which endpoints their links share.

## Recover the six axes from four existing shell sites

Take the four cube vertices whose coordinate product is positive:

$$
A=(1,1,1),\quad B=(1,-1,-1),\quad
C=(-1,1,-1),\quad D=(-1,-1,1).
$$

Every pair differs in exactly two coordinates. For a directed link
from $X$ to $Y$, write $h_{XY}=(Y-X)/2$. Its two nonzero coordinates
are signed units, so it is an edge-class displacement of the cell.
Reversing the link reverses its pole.

| Tetrahedral link | Shell representative |
|---|---|
| $AB$ | $(0,-1,-1)$ |
| $AC$ | $(-1,0,-1)$ |
| $AD$ | $(-1,-1,0)$ |
| $BC$ | $(-1,1,0)$ |
| $BD$ | $(-1,0,1)$ |
| $CD$ | $(0,-1,1)$ |

These six links represent all six edge-class axes exactly once.
The factor $1/2$ converts a coordinate difference of two into the
unit shell offset. It has no adjustable value.

Choosing the four vertices with negative coordinate product gives
the inverted tetrahedron. Its links represent the same six unoriented
axes. The classification requires no preferred tetrahedron.

## A face closes

Orient three links around the face $ABC$. The shared endpoints cancel:

$$
h_{AB}+h_{BC}+h_{CA}
=\frac{(B-A)+(C-B)+(A-C)}{2}=0.
$$

The three displacements have squared length two. Each pair in this
cyclic orientation has dot product $-1$, giving $P=-1$ for the
three-axis invariant. Each of the four faces supplies one such triple.

## A vertex spans volume

Now orient $AB$, $AC$, and $AD$ outward from $A$. Every pair has dot
product $+1$, so $P=+1$. Their Gram determinant is four. Reversing
any selection of poles preserves that determinant. The three axes
therefore span a volume for every pole convention.

Each of the four vertices supplies one such triple. In graph
terminology, the three links incident on a vertex form a *star*.

## Why these two cases exhaust the possibilities

Two links sharing a vertex have a smaller axis angle of 60 degrees.
Disjoint links are perpendicular, as can be checked directly from
the table. An equiangular triple must therefore consist of three
pairwise intersecting links.

Choose two of them, say $AB$ and $AC$. A third link meeting both
either passes through $A$, giving the star $AB,AC,AD$, or joins their
other endpoints, giving the face $AB,AC,BC$. There is no third case.

Thus the count is four faces and four stars. The distinction can be
stated without choosing coordinates: in a star one endpoint belongs
to all three links; in a face each pair shares an endpoint, but no
endpoint belongs to all three.

## Scope

This incidence relation explains the closure counts already obtained
from ternary displacements. It does not assign physical constants to
the vertices or imply that an impulse traverses a face. To use the
distinction as an internal observable, the model would need to specify
how a common endpoint is identified across three link records.
