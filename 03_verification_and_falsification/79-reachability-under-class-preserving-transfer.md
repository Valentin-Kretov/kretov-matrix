# 79. Which shell sites can a class-preserving impulse ever reach?

[Direct transfer at all cell contacts](./78-direct-transfer-at-all-cell-contacts.md) ·
[Directional memory test](./DIRECTIONAL_MEMORY_TEST.md)

## Question and assumptions

At a vertex contact, a corner-class impulse can reach the second
core in one transfer from the shared gate. Which sites of the
second shell can the same impulse reach after further transfers?

Use the ternary displacements in $\{-1,0,+1\}^3$ other than zero.
The class of a displacement is its number of nonzero coordinates.
Follow the class-preserving rule at every arrival, including arrival
at a core. Every direction in the incoming class is available.
Paths may use the surrounding lattice. Count transfers from the
shared gate, after the impulse has arrived there from the first core.

## Exact criterion at any path length

Let $w$ be the displacement from the gate to a target. The following
conditions characterize the targets reachable in finitely many
transfers.

| Incoming class | Condition on $w$ |
|---|---|
| Axial | Every integer displacement is reachable. |
| Edge | The coordinate sum $w_x+w_y+w_z$ is even. |
| Corner | The three coordinates of $w$ all have the same parity. |

For axial steps, concatenate signed unit moves along the three axes.

An edge step changes two coordinates by one unit each, so the
coordinate sum changes by an even integer. Conversely, a target
with even sum has either zero or two odd coordinates. In the
second case one edge step removes both odd residues. The remaining
even coordinates can be reached in increments of two. For example,
$(1,1,0)+(1,-1,0)=(2,0,0)$, with signed and permuted variants.

A corner step changes all three coordinate parities together.
For the converse, two corner steps can produce $(2,0,0)$:
take $(1,1,1)+(1,-1,-1)$. Signs and permutations give every even
coordinate displacement. One additional corner step reaches the
case of three odd coordinates.

These parity relations follow from composing the allowed ternary
moves. A zero component in an edge or axial move is essential
to the distinction between the three classes.

## Complete two-cell check

Place the cores at $0$ and $2c$, with $c$ a nonzero ternary triple.
For every shared gate $g$, take $g$ as the incoming displacement.
A target is any site on the second shell lying outside the first
cell. For each target $p$, apply the criterion to $w=p-g$.

The last column gives the largest shortest-path length among the
reachable targets, measured from the gate. Counts of targets are
per configuration.

| Contact | Gate | Configurations | Targets | Reachable | Max. transfers |
|---|---|---:|---:|---:|---:|
| Face | Face center | 6 | 17 | 17 | 4 |
| Face | Edge midpoint | 24 | 17 | 8 | 2 |
| Face | Corner | 24 | 17 | 4 | 2 |
| Edge | Edge midpoint | 12 | 23 | 11 | 2 |
| Edge | Corner | 24 | 23 | 6 | 2 |
| Vertex | Corner | 8 | 25 | 7 | 2 |

As an independent finite check, enumerate displacements from the
gate in layers of equal path length, through six transfers for
each of the three classes. Keep the first layer containing each
displacement. The resulting reachability decisions agree with the
criterion on all 1,946 configuration–target pairs. The proof above
excludes longer routes to every target marked unreachable.

## What the vertex contact reveals

Choose the gate $g=(1,1,1)$ and second core $C=(2,2,2)$.
The second shell has 26 sites. The gate belongs to both cells,
leaving 25 sites exclusive to the second shell.

Starting at $g$, one corner step reaches $C$. A second corner step
from $C$ can reach any of its eight corners. One is $g$ itself.
This gives explicit two-transfer routes to the other seven.

The six face centers and twelve edge midpoints of the second cell
all have mixed coordinate parities relative to $g$. No sequence
of corner steps can reach them, even by leaving and re-entering
the two-cell region.

A delayed corner response is therefore compatible with continuous
class preservation. A response at a face center or an edge midpoint
attributable to the same initial impulse requires a class change
somewhere along its route. To locate that change at the second core,
one must identify the incoming class there and the class of its
outgoing response.
