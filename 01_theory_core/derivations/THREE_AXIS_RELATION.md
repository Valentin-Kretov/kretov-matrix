# A Joint Relation Among Three Polarity Axes

[Cell axioms](../AXIOMS_AND_POSTULATES.md) · [Intrinsic site identity](./INTRINSIC_SITE_IDENTITY.md) · [Oriented triangle normal](./ORIENTED_TRIANGLE_NORMAL.md)

An opposite pair of shell sites defines an axis through the center. Either pole may represent that axis in a calculation. Which geometric relations survive all such choices?

Consider three edge-class axes represented by displacements $u,v,w$. Each displacement has squared length two. Suppose the smaller angle between every pair of axes is $60^\circ$. Then

$$
|u\cdot v|=|v\cdot w|=|w\cdot u|=1.
$$

These data leave two distinct arrangements of the three axes within the same ternary shell.

## A sign that belongs to the triple

Define

$$
P=(u\cdot v)(v\cdot w)(w\cdot u).
$$

Replacing $u$ by $-u$ reverses the signs of $u\cdot v$ and $w\cdot u$. The two changes cancel in the product. The same holds for reversing either of the other representatives. Permuting the three axes also preserves $P$. A common rotation or reflection preserves every dot product.

Thus $P$ can be computed using any consistent choice of representatives. It requires no privileged pole, ordering of the three axes, or external direction. Its two possible values here follow specifically from the assumption that all three absolute dot products equal one. For other triples in the ternary shell the product can also vanish.

## Two arrangements within the same shell

| Representatives $u,v,w$ | Smaller pairwise axis angles | $P$ | Gram determinant |
|---|---|---:|---:|
| $(1,-1,0),\ (0,1,-1),\ (-1,0,1)$ | $60^\circ,60^\circ,60^\circ$ | $-1$ | $0$ |
| $(1,1,0),\ (1,0,1),\ (0,1,1)$ | $60^\circ,60^\circ,60^\circ$ | $+1$ | $4$ |

In the first row all three representatives satisfy $x+y+z=0$. They lie in one plane and sum to zero. In the second row the three vectors span three dimensions. Both rows use the same center and the same 26-site shell. They select different triples of axes already present in that structure.

## Why the distinction is exact

Write $a=u\cdot v$, $b=v\cdot w$, and $c=w\cdot u$. The Gram matrix records the mutual geometry of all three representatives:

$$
G=
\begin{pmatrix}
2&a&c\\
a&2&b\\
c&b&2
\end{pmatrix}.
$$

Its determinant is

$$
\det G
=8-2(a^2+b^2+c^2)+2abc
=2+2P.
$$

This is the squared volume of the parallelepiped formed by $u,v,w$ in axial lattice units. It establishes the classification for every triple satisfying the stated angle condition:

- If $P=-1$, the volume vanishes. Representatives can be chosen so that all three mutual dot products are $-1$. With that choice, $|u+v+w|^2=6-6=0$, so the three displacements form a closed triangle.
- If $P=+1$, the squared volume is four. No choice of poles can close the three displacements into a triangle, since they are linearly independent.

The product therefore determines whether triangular closure is geometrically available. No update sequence, transfer weight, or fitted coefficient enters the result.

## Meaning for an internal observer

Suppose each pairwise reading retains only the smaller angle between two axes. The three readings are identical in the two arrangements. To recover the distinction, the observer must preserve the identity of the same pole when that axis enters its two comparisons. The choice of pole is free; consistency across comparisons carries the information.

This gives a precise example of a relation available to an internal focus: the answer to “can these three axes close?” is independent of how the focus names their positive ends. The geometry establishes that such a distinction exists. Whether the Active Zero physically registers it remains a question about the state and response of the Matrix.
