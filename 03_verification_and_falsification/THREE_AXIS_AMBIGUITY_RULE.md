# A geometric rule for three-axis ambiguity

[Sparse change identification](./SPARSE_CHANGE_IDENTIFICATION.md)  
[Minimum invisible difference](./MINIMUM_INVISIBLE_SHELL_CHANGE.md)

Suppose exactly three axis trits change, each by $+1$ or $-1$ modulo
three. The receiver records the lowest trit of every quartet sum.
Two facts determine how many three-axis changes fit the record:
whether the three axes share a quartet, and whether their signs agree.

## Why all alternatives can be counted

Let $h$ and $g$ be distinct three-axis changes with the same record.
Their supports must be disjoint. Otherwise their invisible difference
would occupy at most five axes, below the proven minimum of six.

Every invisible difference on six axes has the form

$$
h-g=\mathbf 1_A-\mathbf 1_B
$$

for two distinct quartets $A,B$. Their intersection is unchanged.
The three positive entries lie in $A$ outside the intersection;
the three negative entries lie in $B$ outside the intersection.

Consequently, once $h$, $A$, and $B$ are specified, the alternative
is fixed: $g=h-\mathbf 1_A+\mathbf 1_B$. Counting admissible choices
of quartets therefore exhausts the alternatives.

## Three equal signs

Consider three positive changes. All three must belong to $A$ for an
alternative to exist. If they share no quartet, the record is unique.

If they lie in one quartet $A$, let $p$ be its fourth axis. The
intersection of $A$ and $B$ must be $p$. There are three choices of
another quartet through $p$. Each gives one alternative with three
positive changes on $B$ outside $p$. Including the original gives
four explanations. Reversing every sign preserves the count.

## Two equal signs and one opposite sign

Let the positive axes be $u,v$ and the negative axis be $w$. The pair
$u,v$ determines $A$ uniquely. The quartet $B$ must pass through $w$.

If $w$ also lies in $A$, any distinct $B$ through $w$ intersects $A$
at $w$. But the intersection has zero difference, whereas $w$ carries
a negative difference. Hence no alternative exists.

If $w$ lies outside $A$, each of the four axes of $A$ determines one
quartet through $w$. Intersections at $u$ and $v$ are excluded because
both carry positive differences. Either of the two remaining axes of
$A$ can serve as the intersection. This gives exactly two alternatives,
or three explanations including the original. The argument also covers
two negative signs by reversing all signs.

## Independent count of the records

There are $\binom{13}{3}=286$ unordered supports. Of these,
$13\binom{4}{3}=52$ lie in a quartet. None is counted twice because
two axes determine their quartet. The other 234 supports span more
than one quartet. Each support has two equal-sign assignments and
six mixed-sign assignments.

| Support and signs | Candidates | Explanations per record | Records |
|---|---:|---:|---:|
| One quartet, mixed signs | $52\cdot6=312$ | 1 | 312 |
| No common quartet, equal signs | $234\cdot2=468$ | 1 | 468 |
| No common quartet, mixed signs | $234\cdot6=1404$ | 3 | 468 |
| One quartet, equal signs | $52\cdot2=104$ | 4 | 26 |

Thus 780 records have a unique explanation, 468 have three, and 26
have four. This reproduces the exhaustive enumeration using only
quartet incidence and ternary cancellation.

The result concerns an observer receiving the specified quartet
readings, with at most three changed axes and fixed pole conventions.
It classifies distinguishable records without assigning a probability,
a preferred configuration, or a physical transition law.
