# Reconstructing the Ternary Shell from Local Adjacency

[Reconstruction from distances](./RELATIONAL_SHELL_RECONSTRUCTION.md) · [The whole Matrix and local centers](../GLOBAL_MATRIX_AND_LOCAL_CENTERS.md)

Suppose the 26 shell elements are distinguishable. For each element, record the identities of its shell neighbors one axial step away. The record contains no coordinates, radial classes, opposite pairs, or central site. Which of these can be recovered?

For the complete ternary shell, the neighbor record determines the entire arrangement up to a common permutation and reversal of the three axes.

## 1. The relation being recorded

Write the shell as $S=\{-1,0,+1\}^3\setminus\{(0,0,0)\}$ for the derivation. Two sites are axial neighbors when their triples agree in two coordinates and differ by one in the third. Define a graph with the shell elements as vertices and the unordered axial neighbor pairs as edges.

This graph records a geometric relation. A transfer model may also permit diagonal steps. Selecting the axial relation for reconstruction imposes no restriction on those transfers. Each element retains its full three-coordinate ternary position.

## 2. Identify the three site classes

Count the neighbors of each element. Then, for each element, count how many of its neighbors have degree three.

| Geometric site | Number of sites | Shell neighbors | Neighbors of degree three |
|---|---:|---:|---:|
| Cube vertex | 8 | 3 | 0 |
| Edge midpoint | 12 | 4 | 2 |
| Face center | 6 | 4 | 0 |

At a cube vertex, each axial step toward the interior reaches an edge midpoint. An edge midpoint has two neighboring cube vertices and two face centers. A face center has four neighboring edge midpoints; the axial step toward the cube center leaves the shell.

Thus the graph itself distinguishes all three classes. The degree sum also checks the size of the record: there are $(8\cdot3+12\cdot4+6\cdot4)/2=48$ unordered neighbor pairs.

## 3. Recover the opposite faces

Take two distinct face centers. If the faces meet, their centers have exactly one common neighbor: the midpoint of their shared edge. If they are opposite, they have no common neighbor. Consequently, each face center has a unique opposite face center identifiable from the record.

The resulting three opposite pairs supply three axes. Choose an order for the pairs, then designate one face in each pair as positive. These choices set the coordinate convention.

## 4. Recover every site

Each face center is now labeled $+e_i$ or $-e_i$. The remaining sites follow from incidence alone:

1. **Edge midpoint.** Read its two face-center neighbors and add their coordinate vectors. For example, adjacency to $+e_1$ and $-e_3$ gives the midpoint $(1,0,-1)$.
2. **Cube vertex.** Read its three edge-midpoint neighbors. Collect the distinct face centers adjacent to those midpoints. Exactly three occur, one from each axis pair. Their signs give the vertex coordinates. For example, the faces $+e_1,-e_2,-e_3$ determine $(1,-1,-1)$.
3. **Opposite site.** Once a triple $v$ has been recovered, the label with triple $-v$ identifies its opposite. This recovers all 13 shell pairs.
4. **Central position.** The three segments joining opposite face centers have a common midpoint. In the recovered coordinates it is $(0,0,0)$. The shell record determines this position without recording a central element or any internal state there.

The only choices made were the order of three face pairs and the signs of their axes. All $3!\,2^3=48$ choices preserve adjacency. Once these choices are fixed, every labeled site is fixed. Hence there is no further ambiguity. The number of neighbor pairs and the number of coordinate conventions happen both to equal 48; they count different objects.

## 5. A local test for a proposed exchange

Use the recovered coordinates to describe two edge midpoints, $(1,1,0)$ and $(1,-1,0)$. Exchange their labels and simultaneously exchange the labels on their opposite sites. This preserves every label's radial class and opposite partner.

The local record detects the exchange. The label initially at $(1,1,0)$ retains its adjacency to the face $+e_1$ but loses its adjacency to $+e_2$ and gains adjacency to $-e_2$. One changed relation already distinguishes the two arrangements.

## 6. Scope of the result

A complete labeled axial-neighbor record determines the geometry that the preceding reconstruction obtained from all pairwise distances. It provides a more local target for an internal mechanism: a proposed process need only explain how the relevant neighbor identities become available and how their relations are retained or compared. The theorem assumes those identities can be distinguished.

Recovering the center as a geometric position does not yet recover a state of the Active Zero. Nor does reconstruction select which physical constants occupy the recovered sites. A selection law would have to identify one arrangement from independently specified relations among the constants. The present result establishes how little geometric information is sufficient to distinguish such arrangements once those relations are given.
