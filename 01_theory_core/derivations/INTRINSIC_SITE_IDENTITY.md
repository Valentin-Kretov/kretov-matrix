# Which Site Identities Are Intrinsic to the Shell?

[Reconstruction from local adjacency](./RECONSTRUCTION_FROM_SHELL_ADJACENCY.md) · [Relational reconstruction](./RELATIONAL_SHELL_RECONSTRUCTION.md) · [The whole Matrix and local centers](../GLOBAL_MATRIX_AND_LOCAL_CENTERS.md)

The shell can determine its own geometry from 48 axial neighbor pairs. That result assumes that occurrences of the same element in different records can be recognized. It does not explain how an element acquires a distinct physical role. Here we ask what can be distinguished using the shell geometry alone.

## 1. A symmetry test for an intrinsic site property

Let $G$ be the shell graph. A symmetry of $G$ is a permutation of its sites that preserves all axial neighbor relations. A scalar site property $h$ determined entirely by those relations must satisfy

$$
h(gv)=h(v)
$$

for every site $v$ and every symmetry $g$. Otherwise changing only the coordinate description would change the reported property.

Permuting the three axes and reversing their signs preserves every axial neighbor relation. These transformations can carry any face center to any other face center, any edge midpoint to any other edge midpoint, and any vertex to any other vertex. The three classes are distinguishable from the graph by the neighbor counts derived previously. They are therefore exactly its three symmetry orbits.

It follows that any intrinsic scalar site signature has at most three distinct values. This applies even to a signature calculated from the complete graph around a site. For two sites in the same orbit, a symmetry carries the entire rooted graph of one onto that of the other.

## 2. Relations retain information that individual signatures lose

| Question | What the shell geometry determines |
|---|---|
| Which radial class contains a given site? | The neighbor structure identifies its class as face center, edge midpoint, or vertex. |
| Given a site, which site is opposite it? | Its opposite partner is uniquely recoverable. A symmetry carries the pair to another opposite pair. |
| Which face center is intrinsically the first one? | All six are equivalent under shell symmetries. Selecting one requires further structure or a coordinate convention. |
| Which site carries a specified physical constant? | An assignment requires a relation connecting that physical quantity to the shell. Adjacency supplies no such assignment by itself. |

This distinction matters for the Active Zero hypothesis. An internal description can preserve a definite relation between two elements even when neither element has an intrinsic individual name. The 13 opposite pairs are an exact example: each partner is determined relative to the other, and the pairing is defined throughout the shell.

## 3. Why repeating a symmetric update cannot manufacture identities

Suppose every shell site begins in the same state and a deterministic update $F$ uses only the current states and the intrinsic neighbor relations. Assume the update respects every shell symmetry, so $F(gs)=gF(s)$ for a complete state $s$.

If $gs_0=s_0$, then $gF(s_0)=F(s_0)$. By induction, the same symmetry holds after any finite number of updates. Site states may change, and the three radial classes may develop different responses. Sites within a given orbit retain equal scalar readings under these assumptions. Adding a central state that is itself invariant under all shell symmetries leaves the argument intact.

A structured prior history, directional memory, or distinct physical relations among shell elements would change the preparation. Such a distinction can matter within the Matrix if its origin and its effect enter the law. A table index assigned by a programmer cannot establish that origin.

## 4. A precise test for a unique arrangement of constants

Let $K$ be a proposed set of 26 physically distinguishable quantities. An arrangement is a bijection from $K$ to the shell. Consider the following sufficient test for uniqueness:

1. Define a relation $R$ between quantities in $K$ from the theory of those quantities. Fix its meaning before assigning any quantity to a shell site.
2. Construct the graph $H=(K,R)$. State an independent physical reason why $R$ should correspond to one axial neighbor step.
3. Test whether $H$ is isomorphic to the shell graph $G$. A positive result supplies an arrangement preserving all the specified relations. A negative result rejects this particular correspondence.

If two assignments $f$ and $f'$ both preserve the complete relation in both directions, then $f'\circ f^{-1}$ is a symmetry of $G$. Hence every successful assignment belongs to one equivalence class under cubic symmetry. This gives a complete uniqueness proof **conditional on the independently specified relation**.

For the proposed axial relation, necessary preliminary checks are already available: 26 quantities, 48 unordered related pairs, eight elements of degree three, and eighteen of degree four. Passing those counts is insufficient; the complete adjacency pattern must match. Defining $R$ by first placing the quantities on a cube would make the test circular.

## 5. Consequence for self-identification

The geometry supports a form of structural continuity: its center, radial classes, and opposite pairing can be recovered after any relabeling that preserves the relations. To turn that mathematical invariance into a claim about self-identification, the theory must specify an internal process that retains or recognizes the relation and whose subsequent behavior depends on it.

The concrete open question is therefore: **what independently defined relation between two proposed constants would make them axial neighbors, and what internal response would change if that relation were broken?** An answer would connect the physical identities of the 26 elements to the geometry while leaving the overall coordinate frame free.
