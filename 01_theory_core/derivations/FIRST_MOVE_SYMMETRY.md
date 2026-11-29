# What Can Select the First Balanced Move?

[Balanced-state connectivity](./BALANCED_STATE_CONNECTIVITY.md) · [Exact ternary balance](./EXACT_TERNARY_BALANCE.md) · [Active Zero and local centers](../GLOBAL_MATRIX_AND_LOCAL_CENTERS.md)

The fully pair-balanced state admits 44 minimal coordinated changes. Every change involves three signed shell directions whose vector sum is zero. Which differences among those changes belong to the geometry itself?

## 1. The 44 moves form three symmetry classes

Represent a first move by an unordered triple of signed displacements $\{u,v,w\}$ with $u+v+w=0$. The triple records simultaneous changes in three pair imbalances. It specifies no traversal order.

A cubic symmetry permutes the coordinate axes and may reverse their signs. It preserves squared lengths. Applying all 48 such transformations to each triple gives the following complete classification.

| Squared lengths | Example of a balanced triple | Distinct moves in its symmetry class | Symmetries preserving the example as a set |
|---|---|---:|---:|
| $(1,1,2)$ | $(1,0,0),\ (0,1,0),\ (-1,-1,0)$ | 12 | 4 |
| $(1,2,3)$ | $(1,0,0),\ (0,1,1),\ (-1,-1,-1)$ | 24 | 2 |
| $(2,2,2)$ | $(1,-1,0),\ (0,1,-1),\ (-1,0,1)$ | 8 | 6 |

For each row, the number of images times the number of symmetries preserving the example equals 48. The three image sets are disjoint because their length signatures differ. Together they contain all 44 moves. Thus any two moves in the same row are equivalent under a symmetry of the cube.

A rule can distinguish a row using geometry alone. For example, requiring three equal link lengths selects the last row. That requirement still leaves eight possible moves, and its physical origin would need to be specified. The counts in the table give no transition probabilities.

## 2. Why a completely symmetric preparation cannot select one move

Let $s_0$ denote a complete preparation invariant under every cubic symmetry. Suppose a deterministic law selects one triple $F(s_0)$ and obeys $F(gs)=gF(s)$ for each cubic symmetry $g$. Then

$$
F(s_0)=F(gs_0)=gF(s_0).
$$

The selected triple would have to remain unchanged under every symmetry. No row in the table contains a class of size one. In fact, inversion alone suffices: it takes $\{u,v,w\}$ to $\{-u,-v,-w\}$. A set of three distinct nonzero directions cannot consist entirely of opposite pairs, so inversion changes every candidate triple.

This obstruction concerns a **single selected move** under the stated preparation. A symmetric state can evolve in other variables, and a law can assign symmetric distributions over several moves. Neither possibility, by itself, explains selection of one observed direction.

## 3. Two meanings of central balance

Choose one representative $p_i$ of each opposite pair and let $d_i$ be its ternary imbalance. The central resultant is

$$
M=\sum_{i=1}^{13}d_i p_i.
$$

The following preparations have different symmetry content:

| Preparation | What is known | Consequence for selection |
|---|---|---|
| All $d_i=0$; all other prepared variables are cubically symmetric | Neither the imbalance record nor the remaining state marks a direction. | A deterministic equivariant law cannot select one of the 44 moves. |
| $M=0$ with some $d_i\ne0$ | The pair contributions cancel globally, while their arrangement carries directional information. | Only the symmetries preserving the complete arrangement constrain its next move. A specific update law is still required. |

There is a direct diagnostic in the second case. Inversion changes every nonzero signed pair imbalance to its opposite. Hence a nonzero imbalance pattern cannot be invariant under inversion, even when its resultant is exactly zero. A central measurement of $M$ alone misses this distinction.

## 4. Consequence for the Active Zero

The model need not identify the Active Zero with a featureless initial state. If Zero means sustained global balance, its internal relations can already distinguish a preparation from its inverse. This gives a candidate source of directional information entirely within the Matrix. It does not yet explain how that arrangement arose or which move follows from it.

A discriminating test is to prepare a balanced pattern and its inverted partner. Both have the same central resultant. Under an inversion-equivariant deterministic law, their next imbalance records must also be inverted partners. If those next records are nonzero, they are distinguishable even though a detector reading only the resultant can still report zero in both runs.
