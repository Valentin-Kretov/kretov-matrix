# Relational Reconstruction of the Ternary Shell

[The whole Matrix and local centers](../GLOBAL_MATRIX_AND_LOCAL_CENTERS.md) · [Cell axioms](../AXIOMS_AND_POSTULATES.md)

Suppose 26 distinguishable elements occupy the 26 shell sites, one per site. Can their arrangement be specified entirely through relations among them, without an externally designated origin, axis, or first element?

There are two questions. **Reconstruction** asks whether a given record of relations determines an arrangement. **Selection** asks which record the physical law admits. Here we solve the reconstruction question for squared Euclidean distances on the ternary shell.

## 1. Radial classes and opposite pairs leave an ambiguity

Start with any assignment of 26 distinct labels. Exchange the labels on one opposite pair of edge sites with the labels on another opposite pair of edge sites, moving both members of each pair together. Leave the six face labels and all other labels fixed.

Every label keeps its distance from the center. Every label also keeps the identity of its opposite partner. Yet the two assignments cannot be related by a symmetry of the cube: a symmetry fixing all six individually labeled face sites fixes all three coordinate axes with their signs, hence fixes every site.

Thus even complete knowledge of each element's radial class and opposite partner leaves physically different candidates **if relations to other labeled sites enter the law**.

## 2. Recover the three radial classes from shell-to-shell distances

Let $L$ be the set of labels. Write $v_i$ for the unknown site occupied by label $i$, in axial step units. Suppose the available record is the labeled array

$$
D_{ij}=\|v_i-v_j\|^2,\qquad i,j\in L.
$$

Each entry specifies which two elements it relates. An unlabeled list of distance values loses this information. For the full shell, such a list is identical for every assignment of labels.

The shell has zero vector sum by opposite pairing. Its sum of squared radii is

$$
6\cdot1+12\cdot2+8\cdot3=54.
$$

Summing one row of the distance array therefore gives

$$
\sum_{j\in L}D_{ij}
=26\|v_i\|^2-2v_i\cdot\sum_{j\in L}v_j
+\sum_{j\in L}\|v_j\|^2
=26\|v_i\|^2+54.
$$

| Row sum | Squared radius | Recovered site class |
|---:|---:|---|
| 80 | 1 | Face center |
| 106 | 2 | Edge midpoint |
| 132 | 3 | Vertex |

The six face labels can thus be identified from relations among shell elements alone. No separate reading from a detector at the center is needed for this mathematical reconstruction.

## 3. Recover every signed ternary coordinate

Among the six face sites, two distinct sites have squared separation 4 exactly when they are opposite. All other distinct face pairs have squared separation 2. The distance record therefore identifies three opposite face pairs.

Choose an order for those pairs and designate one member of each as positive. These choices define a coordinate description. Denote the resulting face sites by $+e_i$ and $-e_i$ for axes $i=1,2,3$. For any shell element at $v$,

$$
\|v+e_i\|^2-\|v-e_i\|^2=4v_i.
$$

Equivalently, writing $D(v,a)$ for the recorded squared distance to anchor $a$,

$$
v_i=\frac{D(v,-e_i)-D(v,+e_i)}{4}.
$$

For example, a site with squared distances 6 and 2 to the negative and positive anchors of one axis has coordinate $(6-2)/4=1$ along that axis. Equal distances give coordinate zero. Applying the formula to all three pairs reconstructs the full signed ternary triple for every label.

There are $3!\,2^3=48$ possible choices of axis order and signs. They are precisely the signed permutations of the axes. Hence two valid assignments with the same labeled distance array differ at most by a common cubic symmetry. Once the six face anchors have been identified, the reconstruction itself uses only distances to those anchors.

## 4. What the result establishes for the Matrix

The theorem gives a coordinate-independent way to specify an arrangement. It also exhibits a limit: squared distances are unchanged by reflection. If a proposed internal process distinguishes mirror arrangements, its description must include an orientation-sensitive relation and explain how the Matrix supplies the reference for that orientation.

An internal physical reading of $D_{ij}$ is a further premise. The present cell axioms provide geometric distances. They do not yet specify a process that distinguishes the 26 physical elements and registers their pairwise relations. The labels used in the proof keep track of identities; assigning them on paper does not explain how those identities arise.

Most importantly, **a reconstructible arrangement need not be the only admissible arrangement**. Many different distance records can each determine their own arrangement uniquely. To establish the manuscript's stronger hypothesis, a law specified independently of the desired assignment must single out one equivalence class of records through a stated condition for self-identification. The reconstruction theorem tells us exactly which ambiguity would then remain.
