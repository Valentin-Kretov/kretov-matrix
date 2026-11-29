# 103. When the reference pole is undetermined but its readout is fixed

[Directional counts from an active pole](./102-directional-readout-from-an-active-pole.md)

## What can a triple select by its own geometry?

Let $A$ be an unordered balanced triple of nonzero ternary vectors.
An internal reference selector chooses one member $f(A)\in A$.
If its only input is the triple in the cubic cell, rotating the
configuration must rotate the selection:

$$
f(RA)=Rf(A).
$$

For every proper cubic rotation satisfying $RA=A$, this requires
$Rf(A)=f(A)$. Thus the rotations preserving a triple give a direct
test of whether a particular member can serve as a reference
without an additional orientation mark.

Define the class of a pole by its squared length: 1 for axial,
2 for edge and 3 for corner. For reference $n\in A$, let $D_n(A)$
be the number of positive projections on $n$ minus the number
of negative projections. Retain zero projections as transverse.

## Complete rotation check

Generate all signed coordinate permutations with determinant $+1$.
There are 24. For each of the 44 balanced triples, retain the
rotations that map its unordered set of three vectors to itself.
Intersect their fixed members within that triple.

| Squared lengths | Triples | Preserving rotations per triple | Members fixed by all of them | Active-reference readings |
|---|---:|---:|---|---|
| $(1,1,2)$ | 12 | 2 | Edge pole | Axial: 0; edge: −1 |
| $(1,2,3)$ | 24 | 1 | All three | Axial: 0; edge: 0; corner: −1 |
| $(2,2,2)$ | 8 | 6 | None | Every edge: −1 |

All 1,056 triple–rotation combinations enter this check.
The counts also admit an independent verification. For one
representative of each row, the number of distinct rotated images
is 24 divided by the number of preserving rotations. This gives
12, 24 and 4 respectively. In the last row the inverted triple
belongs to the same four-image orbit or a separate orbit depending
on the action; the total in that row requires two distinct
four-image orbits. Together the rows account for all 44 triples.

## Why the equal-edge reading is fixed

Take three edge vectors $n,u,v$ with $n+u+v=0$.
All three have squared length 2. Since $n+u=-v$,

$$
2=\|n+u\|^2=2+2+2n\cdot u,
\qquad n\cdot u=-1.
$$

The same holds for every distinct pair. Whichever member is used
as reference, its three projections are therefore $2,-1,-1$.
Their signed count is always $-1$.

For example, the coordinate cycle $(x,y,z)\mapsto(z,x,y)$
permutes the members of
$\{(1,-1,0),(0,1,-1),(-1,0,1)\}$ without fixing any of them.
Their scalar readout survives this ambiguity exactly.

## Implication for preparation

For a triple of class $(1,1,2)$, requiring a single internal
active reference forces the edge pole. For class $(1,2,3)$,
geometry distinguishes all three candidates and an additional
selection rule would have to specify which one is used. For
class $(2,2,2)$, the common scalar reading is available even
though a unique internal pole cannot be selected covariantly.

These statements condition on an active reference. Reversing
the reference while holding the triple fixed changes the sign
of the reading. A measurement model still has to identify which
physical relation establishes that orientation.
