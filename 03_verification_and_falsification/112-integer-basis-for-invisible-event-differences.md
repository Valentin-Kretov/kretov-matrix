# 112. An integer basis for invisible event-count differences

[First indistinguishable histories](./111-first-indistinguishable-event-histories.md) ·
[Pole-count incidence matrix](./109-coincidence-counts-for-all-balanced-triples.md)

## Question and result

Let M be the 26-by-44 incidence matrix of directed poles and
balanced event triples. Two event histograms h and g have the
same pole totals exactly when their difference satisfies
$M(h-g)=0$.

There are 21 three-event replacements such that every integer
vector $z$ satisfying $Mz=0$ has a unique expression as an
integer combination of those replacements. A negative coefficient
reverses the orientation of a replacement in the expression.

## Constructing the replacement matrix

Use lexicographic coordinate order with $-1<0<1$.
Generate the 26 nonzero poles in that order. Generate their
three-element combinations in lexicographic order and retain
the 44 with zero vector sum. Number the retained event types
from 1 through 44.

Enumerate nondecreasing triples of event-type numbers, allowing
repetition, in lexicographic order. For each history, sort its
nine pole labels to form a key. When a key occurs a second time,
append a row equal to the later histogram minus the earlier one.
This gives a 48-by-44 integer matrix $A$, in encounter order.

Exact multiplication gives $MA^\mathsf{T}=0$. The rank of $M$
is 23, so its rational kernel has dimension 21.

## Exact certificate

Select the following 21 rows of $A$, using one-based numbering:

`1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 19, 20, 21, 22`

Call the resulting matrix $B$. Select these 21 columns of $B$:

`1, 2, 4, 5, 6, 7, 9, 10, 12, 13, 14, 15, 18, 19, 20, 21, 22, 23, 28, 30, 31`

In the listed order, the square submatrix $U$ satisfies

$$
\det U=-1.
$$

Thus the rows of $B$ are independent and span the rational
kernel of $M$. For any integer kernel vector $z$, write
$z=cB$ in row-vector notation. Restricting to the listed columns
gives $z_J=cU$, hence $c=z_JU^{-1}$. The determinant makes
$U^{-1}$ integral. All coefficients are therefore integers,
and independence makes them unique.

As a separate check, the Smith normal form of the full matrix
$A$ has 21 nonzero diagonal entries, all equal to one.
The selected basis is reproducible; the enumeration order
assigns it no privileged physical role.

## Why an integer decomposition need not be an event path

To execute a replacement, its three input events must be present
at that step. The integer expression for a net difference imposes
no such condition on intermediate histograms.

Step 111 found 253 four-event records with exactly two histories
whose event-type supports are disjoint. A nontrivial three-event
replacement in a four-event history leaves one original event
present. It cannot reach the other history directly. No third
history with the same pole totals exists as an intermediate.
Nevertheless, the certificate above gives an integer decomposition
of the difference for every one of these pairs.

This establishes a lower bound of four on the replacement size
needed for connectivity in all batches. Whether a bound of four
suffices at arbitrary batch size remains open.

[Related mathematical question — Diaconis and Sturmfels,
“Algebraic Algorithms for Sampling from Conditional Distributions”](https://statistics.stanford.edu/technical-reports/algebraic-algorithms-sampling-conditional-distributions)
