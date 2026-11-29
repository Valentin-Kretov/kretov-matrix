# Orientation supplied by the center and the circuit

[Closed shell paths](./CLOSED_PATHS_AND_CIRCULATION.md)  
[Circulation and a transverse reference](./CIRCULATION_AND_TRANSVERSE_REFERENCE.md)

An ordered triangle determines a circulation normal. A distinguished
center outside its plane supplies the missing transverse direction.
Both structures are already present in the original shell example.

## An observable independent of the starting vertex

Let $O$ be the center and let $A,B,C$ be the vertices in traversal
order. Define

$$
n=(B-A)\times(C-A),\qquad J_O=n\cdot(A-O).
$$

The normal is perpendicular to every displacement within the plane.
Consequently,

$$
J_O=n\cdot(A-O)=n\cdot(B-O)=n\cdot(C-O).
$$

Starting the record at another vertex of the same directed circuit
leaves $J_O$ unchanged. Reversing the traversal changes its sign.
The center and all three vertices retain their positions in that test.

Equivalently, $J_O$ is the determinant of the three displacements
from $O$ to $A,B,C$. Its absolute value is six times the volume of
the tetrahedron they form in axial lattice units. It vanishes exactly
when the center lies in the circuit plane, for a nondegenerate triangle.

## The original shell example

Take $O=(0,0,0)$ and the three positive face sites

$$
A=(1,0,0),\qquad B=(0,1,0),\qquad C=(0,0,1).
$$

For the traversal $A\to B\to C\to A$, the normal is $n=(1,1,1)$
and $J_O=1$. For the reverse traversal, $J_O=-1$ in the same frame.

The centroid $G=(1/3,1/3,1/3)$ is the perpendicular projection of
$O$ onto this particular plane. The ray from $O$ through $G$ meets
the shell at $(1,1,1)$. When the traversal reverses, this ray stays
fixed while the normal reverses. Thus the placement of the circuit
selects one of the two poles on the normal axis without consulting
the sign of the current normal.

The fractions in $G$ describe an average of existing positions.
No new lattice site at the centroid is required: $J_O$ can be
calculated directly from any of the three vertices.

## Control: the same circuit geometry through the center

Keep the center fixed and take the directed circuit with vertices

$$
A'=O,\qquad B'=(-1,1,0),\qquad C'=(-1,0,1).
$$

Its three links have the same lengths and directed displacements
as those of the original circuit in the same traversal order.
Its normal is again $(1,1,1)$. Its plane now contains $O$, giving
$J_O=0$ for both traversal directions.

The difference between the two preparations is the placement of the
circuit relative to the center. Link lengths and turn records alone
cannot detect that difference.

## Orientation and observation

A common translation leaves $J_O$ unchanged. Reflecting the coordinate
frame changes the sign assigned to every signed volume. To compare two
nonzero records without an external handedness convention, use

$$
H=\operatorname{sgn}\!\left(J_O^{(1)}J_O^{(2)}\right).
$$

A common reflection preserves $H$. Reversing just one traversal
changes it. The center and circuit therefore supply the spatial
reference; a comparison across observations still requires the
receiver to retain or otherwise access both records.

This derivation concerns a local geometric center. Extending the
result to the Active Zero of the whole Matrix requires a specified
internal relation between that Zero and the observed circuit.
