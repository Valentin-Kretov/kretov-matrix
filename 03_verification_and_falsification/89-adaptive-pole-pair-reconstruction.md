# 89. Six adaptive pole-pair readings identify a balanced triple

[Minimum fixed selections](./88-minimum-pole-pairs-for-balanced-triples.md)

## Observation conditions

One unknown balanced triple remains fixed during observation.
Each reading returns the sign on a chosen labeled pole pair:
minus, zero or plus. Earlier readings remain available when the
next pair is chosen. The objective is exact identification for
every one of the 44 triples, with no prior probabilities assigned.

Seven pairs suffice when all pairs must be chosen in advance.
Allowing the choice to depend on earlier readings reduces the
minimum worst-case number to six.

## Exact search over possible observations

Let $S$ be the triples consistent with the readings so far.
For pair $i$ and trit $r$, let $S_{i,r}$ contain the members of
$S$ giving that reading. Define $D(S)$ as the minimum number of
additional readings sufficient in the worst case.

Set $D(S)=0$ when $S$ contains at most one triple. Otherwise,

$$
D(S)=1+\min_i\ \max_{r:\,S_{i,r}\ne\varnothing} D(S_{i,r}).
$$

In the minimum, use pairs with at least two nonempty outcomes.
Every resulting candidate set is smaller than $S$. A pair that
gives the same reading throughout $S$ cannot improve identification.

The recurrence gives an exact bound in both directions. Any first
choice must resolve its hardest possible branch. Conversely, the
observer can choose a minimizing pair and follow a minimizing
strategy in each branch. The recurrence also specifies which
pair to read next; ties may be resolved in any fixed order.

## What each first reading buys

Each outcome cell below gives the remaining candidate count and
the minimum further readings required in its worst case.
Coordinate symmetries give identical results within each pair type.

| First pair | Minus: candidates / reads | Zero: candidates / reads | Plus: candidates / reads | Worst total reads |
|---|---:|---:|---:|---:|
| Axial | 8 / 4 | 28 / 5 | 8 / 4 | 6 |
| Edge | 5 / 3 | 34 / 5 | 5 / 3 | 6 |
| Corner | 3 / 2 | 38 / 6 | 3 / 2 | 7 |

A first corner reading illustrates the tradeoff. Either sign
leaves only three candidates, distinguishable in two more reads.
A zero leaves 38 candidates whose identification can still
require six further reads. An axial or edge start guarantees
identification within six reads including the first.

## Reproducing the calculation

Generate the 26 nonzero ternary triples and keep their 44
unordered three-element subsets with vector sum zero.
Represent each pole pair by the end whose first nonzero coordinate
is positive. For every candidate triple, record its signed reading
on each of the 13 representatives.

Start the recurrence with all 44 candidates. Try each separating
pair, partition the current candidates by the three recorded
values, and reuse the result whenever a candidate set recurs.
The exhaustive calculation evaluated 4,481 distinct candidate
sets, counting the empty set as a terminal case. It gives
$D(S_{\mathrm{all}})=6$.

This bound uses a stable configuration and retained outcomes.
If reading a pair changes the triple, the next candidate set
depends on the post-reading transition as well as the observed
trit. That transition would need its own dynamical rule.
