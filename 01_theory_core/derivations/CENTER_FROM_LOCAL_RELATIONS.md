# Finding the Center from Local Relations

[The whole Matrix and local centers](../GLOBAL_MATRIX_AND_LOCAL_CENTERS.md) · [Intrinsic site identity](./INTRINSIC_SITE_IDENTITY.md) · [Reconstruction from shell adjacency](./RECONSTRUCTION_FROM_SHELL_ADJACENCY.md)

Can the sites of a ternary cell identify their common center without a designated origin, named axes, or a list of destinations? For a complete, bounded cell, one local comparison suffices. The same comparison also reveals which assumption makes the center identifiable.

## Geometry: what each site can count

Take the 27 sites of one ternary cell. Join two sites when they differ by one axial step. Let $d(v)$ count the neighbors of site $v$ inside this cell. A site can obtain this count from its incident links.

For the proof, write $k(v)$ for the number of nonzero coordinates of $v$. Each zero coordinate permits two axial steps. Each nonzero coordinate permits one step inside the cell. Thus

$$
d(v)=2(3-k(v))+k(v)=6-k(v).
$$

Coordinates establish the identity. The procedure below uses only neighbor counts.

## Candidate process: follow increasing neighbor count

At a site $v$, continue along each link to a neighbor $w$ satisfying $d(w)>d(v)$. Stop when no such neighbor exists. This specifies possible paths. It assigns no pulse amplitude, energy, or physical preference to any path.

Each allowed step changes one nonzero coordinate to zero. It therefore increases the degree by exactly one. Conversely, every nonzero coordinate provides one such step. From a site with $k$ nonzero coordinates, every allowed path ends after exactly $k$ steps at the unique site of degree six. The $k$ coordinates can be cleared in any order, giving $k!$ paths per starting site.

| Starting site | Sites | Neighbors inside cell | Steps to endpoint | Paths per start | Total paths |
|---|---:|---:|---:|---:|---:|
| Face center | 6 | 5 | 1 | 1 | 6 |
| Edge midpoint | 12 | 4 | 2 | 2 | 24 |
| Vertex | 8 | 3 | 3 | 6 | 48 |
| Center | 1 | 6 | 0 | 1 empty path | 1 |

An exhaustive enumeration starting from the 26 shell sites gives 78 paths. Every endpoint coincides. The result is exact for the stated cell and comparison rule. The three possible arrival depths follow from the geometry; they have no time unit until a transport law specifies one.

## Control: remove the cell boundary

Apply the same comparison to all axial links of the homogeneous lattice $\mathbb Z^3$. Every site has degree six. No site has a neighbor of higher degree, and every starting site stops immediately. There is no common endpoint.

This control identifies the information used by the finite-cell procedure: a site must be able to distinguish links belonging to the same cell. In an isolated cube the boundary supplies that distinction. In a lattice of overlapping neighborhoods, counting only the links of a chosen cell already presupposes a way to identify that cell. Using an externally supplied cell label would move the original question into the labeling procedure.

## What the result contributes to the theory

**Structure.** Once the bounded axial cell is given, its center is uniquely recoverable from relations among its parts. No constant labels or fitted weights enter the proof.

**Dynamics.** Increasing-degree routing is one candidate process that makes the center reachable. The geometry explains why this rule converges. A physical realization would also have to explain why a site responds to degree differences and how that response is transmitted.

**Self-description.** All parts can, under the rule, refer to the same site without sharing an external coordinate frame. This is a limited form of internal reference. Recognizing a previous state, identifying the physical constants, and establishing self-conscious experience require further structure.

**Open question.** In the whole Matrix, what internally available relation allows sites to determine which links belong to the same whole? A successful answer must distinguish at least two preparations with identical immediate axial links but different proposed cell membership, and predict a difference in their subsequent response.
