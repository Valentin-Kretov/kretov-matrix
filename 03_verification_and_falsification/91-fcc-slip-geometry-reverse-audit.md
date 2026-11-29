# 91. Reverse audit of FCC slip geometry

[Earlier corner–edge construction](./88-minimum-pole-pairs-for-balanced-triples.md)

## The external result used to select the question

The conventional FCC slip family is written $\{111\}\langle110\rangle$.
It contains four distinct plane orientations, with three slip
directions in each plane. Opposite normals specify the same plane
orientation; opposite slip directions count as one line here.

This known result motivated the comparison. The internal question
is whether the ternary cell reproduces the full plane–line incidence
relation and whether that relation selects the physical roles.

## Derivation from the cell

Pair each nonzero ternary direction $v$ with $-v$. The resulting
13 axes comprise three axial, six edge and four corner axes.
Choose a corner representative $n=(a,b,c)$ with entries $\pm1$.

An edge vector perpendicular to $n$ has one zero coordinate.
Once that coordinate is chosen, the two remaining signs must
cancel in the dot product. Up to overall sign, the three lines are

$$
(b,-a,0),\qquad (c,0,-a),\qquad (0,c,-b).
$$

Thus each corner normal defines a plane containing exactly three
edge lines. Conversely, each edge line lies in exactly two of
the four planes: orthogonality fixes the relative signs of two
normal components and leaves the third sign free.

For example, the plane normal to $(1,1,1)$ contains the lines
through $(1,-1,0)$, $(1,0,-1)$ and $(0,1,-1)$. These are precisely
the three unoriented $\langle110\rangle$ lines in the $(111)$
plane. Signed coordinate permutations give the other planes.

## Exhaustive control over the choice of roles

Take each of the 13 axes in turn as a plane normal. Take each
of the same 13 axes as a candidate line and test $n\cdot d=0$.
Each table entry counts ordered incidences across the entire class.

| Normal class | Axial line | Edge line | Corner line |
|---|---:|---:|---:|
| Axial | 6 | 6 | 0 |
| Edge | 6 | 6 | 12 |
| Corner | 0 | 12 | 0 |

The two entries of 12 expose the limitation of a numerical match.
Corner normals and edge lines give four planes with three lines
each. Edge normals and corner lines give six planes with two
lines each. Only the first assignment reproduces the specified
FCC orientations and their grouping.

## Physical question left open

The ternary coordinates determine the incidences without a fitted
coefficient. The comparison assigns the physical roles of plane
normal and slip direction using crystallographic information.
To derive that assignment internally, a material-state or transfer
law must distinguish the two roles before consulting the observed
slip family. The present calculation gives no activation stress
or prediction of which system moves under a particular load.

[Crystallographic reference: Weizmann Institute, lecture notes on crystal defects](https://www.weizmann.ac.il/MCMS/igorl/sites/materials.igorl/files/uploads/4_-_defects_in_crystalls_11.pdf)
