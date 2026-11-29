# Exhaustive check of the three-axis closure criterion

[Three-axis derivation](../01_theory_core/derivations/THREE_AXIS_RELATION.md)  
[First-move classification](../01_theory_core/derivations/FIRST_MOVE_SYMMETRY.md)

## Claim

Take three distinct edge-class axes whose pairwise smaller angles are
all 60 degrees. Choose one pole on each axis, with vectors $u,v,w$.
The quantity

$$
P=(u\cdot v)(v\cdot w)(w\cdot u)
$$

is unchanged when any representative is reversed. The claim is that
some choice of poles closes the triangle exactly when $P=-1$.

## Why eight triples exhaust the test

The twelve edge sites form six opposite pairs, hence six axes.
Group these axes by the coordinate that vanishes. Each of the three
groups contains two axes. For example, the group with $z=0$ has
representatives $(1,1,0)$ and $(1,-1,0)$.

The two axes in one group are perpendicular. Axes from different
groups share exactly one nonzero coordinate, so the absolute value
of their dot product is one. Their smaller angle is 60 degrees.

A qualifying triple must therefore contain one axis from each group.
There are exactly $2\cdot2\cdot2=8$ such triples among the 20 possible
triples of distinct edge axes.

## Independent closure test

For each qualifying triple, calculate $P$. Then enumerate all eight
pole choices and directly test the vector sum $u+v+w$. This checks
closure independently of the Gram determinant formula.

| Sign of $P$ | Axis triples | Pole choices per triple that close |
|---|---:|---:|
| $-1$ | 4 | 2 |
| $+1$ | 4 | 0 |

All 64 pole choices were checked. For each one, the squared scalar
triple product also agreed with the prediction:

$$
\bigl[u\cdot(v\times w)\bigr]^2=2+2P.
$$

## Reconciliation with the first-move count

Four triples of axes admit closure. Each provides two signed triples
of displacements, related by reversing all three poles. This gives
eight unordered signed triples of squared-length type $(2,2,2)$,
as counted in the first-move classification.

Ordering the three displacements gives six traversal orders per signed
triple, hence 48 ordered equilateral returns from a fixed origin.
The figures 4, 8, and 48 count different objects: axis triples, signed
displacement triples, and ordered routes.

The verified result concerns geometric closure. A physical prediction
of circulation still requires a law that assigns transfers to a route.
