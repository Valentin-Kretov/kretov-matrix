# 93. One plane criterion across all three transfer classes

[Class-preserving reachability](./79-reachability-under-class-preserving-transfer.md) ·
[Edge-step lattice and nearest-neighbor planes](./92-fcc-geometry-from-edge-reachability.md)

## Question

Step 92 retained all edge steps and found the planes through the
origin containing the most nearest neighbors. Apply that same
criterion to each pure transfer class. Use the existing axial
coordinate units and Euclidean distance throughout. Count opposite
nearest-neighbor vectors as one axis.

## Reachable sites and shortest vectors

**Axial steps.** Signed unit moves reach every integer triple.
The six shortest nonzero displacements lie on the three coordinate
axes. Each pair of axes spans a coordinate plane. The third axis
lies outside it.

**Edge steps.** The reachable triples have even coordinate sum.
Their twelve shortest nonzero displacements are the signed
permutations of $(1,1,0)$. Step 92 shows that four corner-normal
planes each contain three of the resulting six nearest axes.

**Corner steps.** Each step changes the parity of every coordinate.
A reachable triple therefore has three even or three odd coordinates.
Conversely, two corner steps give $(2,0,0)$, for example

$$
(1,1,1)+(1,-1,-1)=(2,0,0).
$$

Signs and coordinate permutations generate every even triple.
Adding one corner step reaches the odd triples. In the conventional
cube of side two, the sites are its eight corners and its center.
This is the body-centered cubic lattice.

Its eight corner steps have squared length three. Every other
nonzero reachable displacement has squared length at least four.
There are four nearest axes. Each pair spans a plane whose normal
is a signed permutation of $(1,1,0)$. For example, the nearest
axes through $(1,1,1)$ and $(1,1,-1)$ span the plane $x-y=0$.
Neither of the other two nearest axes lies in it.

## Exhaustive plane check

Any plane containing two nearest axes is fixed by their span.
For each regime, enumerate the unordered pairs of distinct axes,
reduce their cross products to unoriented primitive normals, and
count the nearest axes perpendicular to each normal. The three
enumerations require respectively 3, 15 and 6 cross products.
A plane omitted by this enumeration contains at most one nearest
axis and cannot attain the maximum in any of the three regimes.

| Step class | Nearest axes | Maximizing plane family | Plane orientations | Axes per plane | Incidences |
|---|---:|---|---:|---:|---:|
| Axial | 3 | $\{100\}$ | 3 | 2 | 6 |
| Edge | 6 | $\{111\}$ | 4 | 3 | 12 |
| Corner | 4 | $\{110\}$ | 6 | 2 | 12 |

The two counts of twelve encode different incidences. In the edge
regime a corner direction supplies a plane normal. In the corner
regime a corner direction is itself a shortest displacement.
Reachability determines the role once the regime is specified.

## External check and limit

For body-centered cubic metals, crystallographic descriptions
include slip along $\langle111\rangle$ in the plane families
$\{110\}$, $\{112\}$ and $\{123\}$. Test all three families
against the four nearest corner axes.

A representative normal $(1,1,0)$ is perpendicular to two corner
axes. For $(1,1,2)$, a perpendicular signed corner vector must
satisfy $a+b=-2c$, forcing $a=b=-c$. This leaves one axis.
For $(1,2,3)$, the equation $a+2b=-3c$ likewise forces
$a=b=-c$. Coordinate permutations and sign changes preserve
these counts across each family.

The geometric criterion therefore singles out $\{110\}$.
It does not explain activation of the other two observed families.
A physical account still needs a rule selecting the material
regime and determining its response to load. No parameter was
introduced to recover the missing families.

[Crystallographic comparison — NPTEL, lecture on slip systems](https://archive.nptel.ac.in/content/storage2/courses/113105023/Lecture9.pdf)
