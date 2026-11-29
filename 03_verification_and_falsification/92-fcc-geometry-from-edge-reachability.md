# 92. FCC geometry from edge-step reachability

[Edge-step reachability](./79-reachability-under-class-preserving-transfer.md) ·
[Reverse audit of slip geometry](./91-fcc-slip-geometry-reverse-audit.md)

## Which lattice do edge steps generate?

Start at the origin and allow all signed permutations of $(1,1,0)$.
Each step changes the coordinate sum by an even integer. Conversely,
if an integer target has two odd coordinates, one edge step makes
both even. Every remaining even displacement can be built from
two-step axial moves such as $(1,1,0)+(1,-1,0)=(2,0,0)$.
The reachable sites are exactly

$$
L=\{(x,y,z)\in\mathbb Z^3:x+y+z\ \text{is even}\}.
$$

In the closed cube $[0,2]^3$, the sites of $L$ are the eight corners
and the six face centers. Translation by two along each coordinate
axis repeats the pattern. This constructs a face-centered cubic
lattice in the existing axial units.

## What the nearest sites determine

The nonzero integer vectors of squared length one are absent from
$L$. Its vectors of squared length two are exactly the twelve signed
edge steps. They give six unoriented nearest-neighbor axes.

Consider all planes through the origin. Any plane containing two
distinct nearest-neighbor axes is determined by that pair. Thus
all planes containing at least two such axes can be found by checking
the fifteen unordered pairs of axes.

If the two axes have the same zero coordinate, they span a coordinate
plane. For example, $(1,1,0)$ and $(1,-1,0)$ span $z=0$.
If they have different zero coordinates, their cross product has
three components of magnitude one. Their plane has a corner normal.

| Plane normal | Plane orientations | Nearest axes per plane | Nearest sites per plane |
|---|---:|---:|---:|
| Axial | 3 | 2 | 4 |
| Corner | 4 | 3 | 6 |

Direct enumeration gives each axial normal once and each corner
normal three times. This accounts for all pairs:
$3\binom{2}{2}+4\binom{3}{2}=15$.
Every plane outside the table contains at most one nearest axis.
The four corner-normal planes are therefore the unique maximizers
of the number of nearest neighbors in a plane through a site.

## Resolving the role ambiguity from step 91

For the normal $(1,1,1)$, the three nearest axes in the plane are
represented by $(1,-1,0)$, $(1,0,-1)$ and $(0,1,-1)$.
Coordinate reflections generate the other three plane orientations.
This gives twelve plane–line incidences.

In step 91, transposing the normal and line classes also gave twelve.
The present construction distinguishes their roles: a corner vector
cannot be a nearest displacement in $L$. The edge vectors arise as
nearest displacements, and the corner normals arise upon maximizing
their coplanar count.

## Physical scope

The external comparison motivated examining the edge-only regime.
Once that regime is specified, the lattice, nearest displacements
and four maximizing plane orientations follow without an adjustable
parameter. They reproduce the geometry of the conventional FCC
slip family. Predicting slip in a particular material still requires
a material state, an applied load and a law for its response.

[Crystallographic comparison — IIT Bombay, The Crystalline State](https://homepages.iitb.ac.in/~alsangle/MM219_Lectures_23-25.html)
