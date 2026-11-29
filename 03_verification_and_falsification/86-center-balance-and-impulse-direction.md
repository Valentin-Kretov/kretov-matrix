# 86. Central position, zero resultant, and impulse direction

[What a return to the center can reveal](./85-what-a-return-to-center-can-reveal.md)

## Which zero is being observed?

The focus occupies the central site $p=(0,0,0)$.
All 26 shell sites remain present. To test what balance alone can
determine, select a set $A$ of distinct shell directions and count
each selected direction once. This equal-contribution test specifies
a geometric configuration. It assumes no physical emission law.

Three observations are available:

- **Central position:** the coordinate of the focus is zero.
- **Zero resultant:** the vector sum of the selected directions is zero.
- **Opposite-pair balance:** for each selected direction $v$,
  its opposite $-v$ is also selected.

The third condition implies the second by cancellation within pairs.
The converse already fails with three selected directions.

## Smallest balanced configuration without an opposite pair

Consider the set

$$
A=\{(1,0,0),(0,1,0),(-1,-1,0)\}.
$$

Its resultant is zero. Its inverted set $-A$ also has zero resultant,
yet the two sets have no direction in common. A detector that records
only the resultant gives the same reading for both. A detector that
records which shell sites respond can distinguish them.

Three is the smallest possible size for this distinction. A single
shell direction is nonzero. Two equal contributions sum to zero
exactly when their directions are opposite.

## Exhaustive finite check

Take all nonzero triples in $\{-1,0,+1\}^3$. For each unordered
selection of one, two or three distinct triples, sum its coordinates
and check whether inversion preserves the selection.

| Selected directions | Selections checked | Zero resultant | Zero resultant and inversion symmetry |
|---|---:|---:|---:|
| 1 | 26 | 0 | 0 |
| 2 | 325 | 13 | 13 |
| 3 | 2,600 | 44 | 0 |

The 44 balanced triples form 22 pairs under inversion.
An independent count gives the same total. For three ordered
vectors to sum to zero, each coordinate column must be either
$(0,0,0)$ or a permutation of $(-1,0,+1)$. This gives $7^3=343$
ordered arrays. Remove the all-zero array and the $3\times26$
arrays containing exactly one zero vector. The remaining 264
arrays have three distinct nonzero vectors: a repeated nonzero
vector would require a component of magnitude two in the third.
Dividing by the six orderings gives $264/6=44$.

## What a rule at the center would have to explain

Suppose a deterministic response rule respects inversion: inverting
its complete input state inverts its selected output directions.
If the input state itself is unchanged by inversion, its output
must also be unchanged by inversion. Such a state cannot select
one particular balanced triple from a pair $A,-A$.

A zero resultant alone leaves room for an oriented response.
To predict which response occurs, the model must identify a
presently distinguishable relation that selects its orientation,
or specify a law giving the possible outcomes. The central
coordinate and the fixed locations of the 26 poles supply
neither selection by themselves.
