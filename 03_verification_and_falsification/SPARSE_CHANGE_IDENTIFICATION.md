# Identifying changed axes from quartet readings

[Minimum invisible difference](./MINIMUM_INVISIBLE_SHELL_CHANGE.md)  
[Quartet readout](../01_theory_core/derivations/QUARTET_READOUT_AND_TERNARY_CARRY.md)

Compare two records taken with the same axis identities and pole
conventions. Subtract each old quartet trit from its new value modulo
three. Write $h$ for the unknown axis differences and $Ah$ for the
thirteen observed quartet differences. The observer knows an upper
bound on the number of changed axes.

## Exact recovery through two changed axes

Suppose two candidates $h$ and $g$ each change at most two axes and
produce the same record. Then $A(h-g)=0$, and their difference is
supported on at most four axes. The smallest nonzero invisible
difference has support six. Hence $h=g$.

The same argument distinguishes every candidate of size two or less
from every candidate of size three: their difference has support at
most five. Ambiguity first occurs between two three-axis candidates.
If they give the same record and differ, their supports must be
disjoint. Otherwise their difference could not reach size six.

## Exhaustive classification at three axes

Choose three of the thirteen axes and assign each a nonzero difference
of either sign. There are $\binom{13}{3}2^3=2288$ candidates. For each
one, sum its entries on each quartet modulo three. Group candidates
whose thirteen recorded trits agree.

| Candidates per observed record | Distinct records | Three-axis candidates |
|---:|---:|---:|
| 1 | 780 | 780 |
| 3 | 468 | 1,404 |
| 4 | 26 | 104 |

The candidate count is $780+3\cdot468+4\cdot26=2288$. All 339
candidates changing zero, one, or two axes give distinct records:
$1+26+312=339$. None of those records occurs in the three-axis table.
These conclusions assume the stated support bound. Without it, every
attainable record still admits 729 shell differences.

## Why four explanations can share one identifiable axis

Fix an axis $p$. Four quartets pass through it. Choose one of them,
$L$, leave $p$ unchanged, and place a $+1$ difference on the other
three axes of $L$. The following record results:

| Observing quartet | Exact sum | Recorded trit |
|---|---:|---:|
| $L$ itself | 3 | 0 |
| Any other quartet through $p$ | 0 | 0 |
| Any quartet avoiding $p$ | 1 | $+1$ |

Every quartet avoiding $p$ meets $L$ once, at a changed axis. The
thirteen recorded trits therefore depend on $p$ alone. Choosing any
of its four quartets gives the same record.

The four zero-reading quartets have exactly one common axis, so the
observer can recover $p$ uniquely. Retaining the carry would also
identify $L$: it is the only quartet whose exact sum is three.
Reversing all three changes gives the corresponding negative example.
The 13 choices of $p$ and two choices of sign account for all 26
four-candidate records in the enumeration.

## Interpretation

In the four-candidate case, every changed axis belongs to a triple
away from $p$, yet the common unchanged axis is the feature recovered
without ambiguity. Thus an observation can determine a relation
shared by several configurations while leaving their individual
members unresolved. Here the recovered reference is one shell axis.
Identifying it with the central Zero or with a physical observer
would require a separate argument.
