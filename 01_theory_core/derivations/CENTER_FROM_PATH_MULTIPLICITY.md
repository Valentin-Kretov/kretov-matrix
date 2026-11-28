# Distinguishing the Center by Shortest-Path Multiplicity

[Cell from two marked sites](./CELL_FROM_TWO_EVENTS.md) · [Center from local relations](./CENTER_FROM_LOCAL_RELATIONS.md)

Two opposite vertices of a ternary cell determine a 27-site interval in the axial lattice. Seven sites are three axial steps from both endpoints. Can signals from the endpoints distinguish the center without first reconstructing the interval and counting its internal neighbors?

## 1. Equal arrival times leave seven candidates

Use coordinates $a=(0,0,0)$ and $b=(2,2,2)$ for the proof. A site reached from both endpoints in exactly three axial steps lies on a shortest path between them, since $d(a,b)=6$. Its coordinates belong to $\{0,1,2\}$ and sum to three.

The possibilities are $(1,1,1)$ and the six permutations of $(0,1,2)$. Thus simultaneous first arrival after three steps identifies the entire middle layer. The two arrival times are identical at every site in this layer.

## 2. Count how many shortest paths arrive

Let $N_a(v)$ and $N_b(v)$ count shortest axial paths to $v$ from the respective endpoints. At the center, a path from either endpoint uses each of the three axes once. Those steps can occur in $3!=6$ orders.

At a site such as $(0,1,2)$, a path from $a$ takes one step on one axis and two identical steps on another. There are $3!/2!=3$ orders. From $b$ the axis roles change, but the count remains three.

| Middle-layer site | Number of sites | Paths from $a$ | Paths from $b$ | Complete shortest paths through each site |
|---|---:|---:|---:|---:|
| Center $(1,1,1)$ | 1 | 6 | 6 | 36 |
| Permutations of $(0,1,2)$ | 6 | 3 | 3 | 9 |

The last column counts complete paths by joining a prefix from $a$ to $v$ with a suffix from $v$ to $b$. Every such pair joins uniquely. Every complete shortest path crosses the middle layer exactly once. This yields an independent check against the direct count of six-step paths:

$$
36+6\cdot9=90=\frac{6!}{2!\,2!\,2!}.
$$

The center lies on $36/90=2/5$ of all shortest paths. Each of the six other sites lies on $9/90=1/10$. These fractions count routes. Interpreting them as measured transfer fractions requires a law giving the routes equal weight and preserving their contributions.

## 3. A local protocol that recovers the distinction

Launch one tagged message from each endpoint at the same update. Use axial links with one update per link. For each source separately, a site keeps its earliest arrival update and the total count received at that update. Each source initializes its own count to one.

A site sums all counts received from the preceding distance layer at first arrival. On the next update it forwards the sum to its axial neighbors. Later arrivals for the same source can be discarded. This computes the shortest-path count: every shortest path has exactly one final incoming link, and removing that link leaves a shortest path to the preceding site.

In the unbounded axial lattice, the first common arrival from both sources occurs at update three. Earlier common arrival would contradict the six-step endpoint separation. At that update the center records $(6,6)$ and each other meeting site records $(3,3)$. The center is the unique maximizer of either source count among the first meeting sites. The distinction remains available even though their arrival times agree.

This protocol uses integer message counts. It requires distinguishable sources, equal link delays, and accumulation of simultaneous arrivals before forwarding. A medium that merely signals the presence of an arrival loses the multiplicity information. No energy-conservation law for a physical pulse follows from copying an integer count to several neighbors.

## 4. Consequence for internal recognition

The preceding construction identified the center after the cell boundary had been recovered. Here two interiorly distinguishable sources produce a signature at the center through local propagation. A simulation can check the mechanism by keeping the same endpoints and delays while changing only the receiver: a time-only receiver reports seven equivalent meetings; a receiver preserving shortest-path counts resolves one center.

The result concerns one prepared pair of opposite vertices. The counts can be recomputed for the other three opposite-vertex pairs of the same cube; all four preparations select the same site. What remains open is how the Matrix marks such source events and whether its physical response preserves the multiplicity carried by the record.
