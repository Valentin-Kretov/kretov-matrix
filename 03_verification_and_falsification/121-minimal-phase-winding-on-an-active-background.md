# 121. Minimal preparation of phase winding on an active background

[Phase defects and intrinsic adjacency](./120-phase-defects-on-an-active-background.md)

## One displaced phase

Consider a synchronized background on the existing graph with
26 neighbors per interior node. Choose its current phase as zero.
This choice changes no relative reading. For a directed link use
$d_{ij}=B(\phi_j-\phi_i)$, where $B$ gives the balanced ternary
residue. For an ordered triangle use
$W_{ijk}=(d_{ij}+d_{jk}+d_{ki})/3$.

Shift one node by either nonzero phase increment. All 26 incident
links acquire a mismatch. Every triangle through that node still
contains two equal background phases, so its winding is zero.
All other triangles retain their original readings.

There are 132 triangles through an interior node. This follows
by counting common neighbors over its 26 incident links and
dividing by two:

$$
(6\cdot16+12\cdot10+8\cdot6)/2=132.
$$

Direct enumeration of adjacent unordered neighbor pairs gives
the same count.

## Two displaced phases

A nonzero triangular winding requires three distinct phases.
With only two displaced nodes, both must lie on the triangle,
and their phases must be the two different nonbackground values.
The nodes must therefore be adjacent and have a common neighbor.
Conversely, each common neighbor then completes a winding triangle.

| Common neighbors of the chosen link | Such links from one interior node | Winding triangles for opposite shifts |
|---:|---:|---:|
| 16 | 6 | 16 |
| 10 | 12 | 10 |
| 6 | 8 | 6 |

All other triangles have zero winding. Equal shifts on the two
nodes also give zero winding everywhere. Reversing a triangle's
traversal reverses its sign. The table counts nonzero triangles
without assigning a common physical orientation to different loops.

The check covered all 26 choices of the second node and all four
assignments of nonbackground phases to the ordered pair. No
update law, propagation speed or exchange probability enters it.

## A local consistency identity

Take any four mutually adjacent nodes $i,j,k,l$. Use the boundary
orientation of their four triangular faces. Antisymmetry of each
link reading gives

$$
W_{jkl}-W_{ikl}+W_{ijl}-W_{ijk}=0.
$$

Every directed edge contribution cancels its reverse in this
sum. The identity uses adjacency and orientation alone.

If fewer than three phases occur on the four nodes, all four
windings vanish. If all three phases occur, one phase is repeated.
Exactly two faces then contain all three phases, and their
boundary-oriented windings have opposite signs. Exhausting the
$3^4=81$ assignments gives 45 cases with no winding faces and
36 with exactly two.

## Two initial conditions for a dynamical test

Use identical backgrounds, boundary conditions and update
schedules. In one preparation shift one node. In the other,
shift two adjacent nodes in opposite phase directions. Record
both the link readings and the triangular windings at each update.

The first preparation tests whether the dynamics generates
circulation from a mismatch. The second tests what the same rule
does to existing circulation. Boundary cancellation is an exact
per-snapshot check in both runs. Persistence, motion and decay
are separate outcomes that require a specified evolution law.
