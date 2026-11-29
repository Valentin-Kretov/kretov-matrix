# Thirteen shell axes from one tetrahedron

[Tetrahedral edge relations](./TETRAHEDRAL_EDGE_RELATIONS.md)  
[Cell axioms](../AXIOMS_AND_POSTULATES.md)

Take the same four shell vertices used in the face-cycle construction,
in coordinates relative to the cell center:

$$
A=(1,1,1),\quad B=(1,-1,-1),\quad
C=(-1,1,-1),\quad D=(-1,-1,1).
$$

Their centroid is the origin because $A+B+C+D=0$. Three relations
among these four vertices recover all the opposite pairs of the cell.

## Four vertex axes

For each tetrahedral vertex $X$, take the pair $X,-X$. The four chosen
vertices and their negatives give all eight cube corners. These are
four axes of squared radius three.

Each axis also identifies a face of the tetrahedron. For example,
$A\cdot B=A\cdot C=A\cdot D=-1$. Thus $B,C,D$ lie in the plane
$A\cdot x=-1$, whose normal is $A$. The triangle on the opposite face
therefore has a normal along the same shell axis as the omitted vertex.
This connects the four vertex axes directly to the four planar triples
of the preceding derivation.

## Six edge axes

For each unordered vertex pair $X,Y$, take the two displacements

$$
\pm\frac{Y-X}{2}.
$$

Two coordinates of $Y-X$ have magnitude two; the third is zero.
The six tetrahedral edges give six distinct axes and all twelve
edge-midpoint sites of the cube. In particular, the half-difference
for $AB$ is $(0,-1,-1)$.

## Three axes from opposite edge midpoints

The four vertices can be partitioned into two unordered pairs in
exactly three ways. For each partition $XY\mid ZW$, take the actual
midpoints of the two tetrahedral edges. The centroid identity gives

$$
\frac{X+Y}{2}=-\frac{Z+W}{2}.
$$

| Opposite edges | First midpoint | Second midpoint |
|---|---|---|
| $AB\mid CD$ | $(1,0,0)$ | $(-1,0,0)$ |
| $AC\mid BD$ | $(0,1,0)$ | $(0,-1,0)$ |
| $AD\mid BC$ | $(0,0,1)$ | $(0,0,-1)$ |

These six midpoints are the six face centers of the cube. The origin
is the common midpoint of all three midpoint pairs.

The distinction between the two edge constructions matters. For the
same edge $AB$, its half-difference $(B-A)/2$ gives an edge-class
shell site, while its midpoint $(A+B)/2$ gives a face-class site.
Both follow from the same endpoints, with no additional parameter.

## Completeness and symmetry

| Tetrahedral relation | Axes | Poles | Squared radius |
|---|---:|---:|---:|
| A vertex and its opposite through the center | 4 | 8 | 3 |
| The two orientations of an edge half-difference | 6 | 12 | 2 |
| Midpoints of opposite edges | 3 | 6 | 1 |

The three families are disjoint because their squared radii differ.
Their 26 poles exhaust the noncentral sites of the ternary cell.
Replacing $A,B,C,D$ by their negatives exchanges pole signs and leaves
the full set of axes unchanged.

The construction establishes a geometric equivalence. It starts from
four vertices of an already specified cell. It therefore supplies a
compact internal description of the 13 pairs, while the physical
identity and dynamics of those pairs require independent relations.
