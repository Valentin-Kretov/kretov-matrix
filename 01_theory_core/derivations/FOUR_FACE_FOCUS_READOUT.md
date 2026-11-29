# Locating the focus from four tetrahedral face readings

[Center-relative circulation](./CENTER_RELATIVE_CIRCULATION.md)  
[Thirteen axes from one tetrahedron](./THIRTEEN_AXES_FROM_ONE_TETRAHEDRON.md)

One face reading is unchanged when the focus moves parallel to that
face. Four faces of the same tetrahedron resolve this ambiguity.
The construction uses existing sites and keeps each face identifiable
by its opposite vertex.

## Define the four readings

Use the tetrahedral vertices from the shell construction:

$$
A=(1,1,1),\quad B=(1,-1,-1),\quad
C=(-1,1,-1),\quad D=(-1,-1,1).
$$

Write $V=\{A,B,C,D\}$. For every vertex $v$, its opposite face lies
in the plane $v\cdot x=-1$: each of the other three vertices has
dot product $-1$ with $v$. The vector $v$ points from that face
toward its omitted vertex, fixing the positive side geometrically.

For a focus at $p$, define the signed face reading

$$
h_v(p)=1+v\cdot p.
$$

It is zero on the face plane and positive on the side containing
the omitted vertex. In axial step units, its value divided by
$\sqrt{3}$ is the signed perpendicular distance to the plane.
This is a geometric readout. No travel time or force is assumed.

## Recover the focus and identify the center

The four vertices sum to zero. Consequently every focus satisfies

$$
h_A+h_B+h_C+h_D=4.
$$

The sum is a consistency check. The position is carried by the
differences among the four readings. In fact,

$$
p=\frac14\sum_{v\in V}h_v(p)\,v.
$$

To verify the inverse, expand $h_v=1+v\cdot p$. The constant terms
sum to zero. In the remaining sum each squared coordinate contributes
four and each mixed coordinate product sums to zero. The result
before division is exactly $4p$.

At the center the readings are $(1,1,1,1)$. Conversely, if all four
readings agree, their fixed sum forces each to equal one, and the
inverse gives $p=0$. An observer comparing the four readings can
therefore recognize the local center without naming any coordinate
axis. Recovering a particular off-center site also requires retaining
the identity of each face.

## Exact signatures across the ternary cell

The table sorts each quartet in descending order to display its shape.
Reconstruction uses the original face labels.

| Focus position | Number of sites | Sorted readings |
|---|---:|---|
| Center | 1 | $(1,1,1,1)$ |
| Face center of the cube | 6 | $(2,2,0,0)$ |
| Edge midpoint of the cube | 12 | $(3,1,1,-1)$ |
| Vertex of the chosen tetrahedron | 4 | $(4,0,0,0)$ |
| Opposite of a chosen tetrahedral vertex | 4 | $(2,2,2,-2)$ |

The signs have a direct meaning. A negative reading places the focus
across a face plane from its omitted vertex. This occurs because the
cube extends beyond the chosen tetrahedron. The last two rows exchange
roles if the inverted tetrahedron is used as reference.

The readings are integer sums of ternary coordinates. Their full
range here, from $-2$ to $4$, fits in two balanced trits per reading.
The inverse above uses their full values.

## What a change of focus registers

For a displacement $s$ of the focus relative to the same tetrahedron,

$$
h_v(p+s)-h_v(p)=v\cdot s.
$$

For example, one positive axial step along $x$ changes the readings
on $A,B,C,D$ by $(+1,+1,-1,-1)$. The sum stays fixed, while the
individual face records determine the displacement. A common
translation of the focus and the reference faces leaves all four
signed distances unchanged.

This proves identification relative to a specified local tetrahedral
reference. The physical question is which interactions, if any,
make these four face readings available within the Matrix.
