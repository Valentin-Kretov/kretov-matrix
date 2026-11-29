# 110. When balanced pole totals cannot come from balanced triples

[Reconstruction from individual and coincidence counts](./109-coincidence-counts-for-all-balanced-triples.md)

## The inverse question

Suppose each event activates three distinct directed poles whose
vectors sum to zero. Only the 26 separate pole totals survive.
Before reconstructing any histogram, can the totals themselves
rule out this event model?

Let $m_v$ count the appearances of pole $v$ in $N$ events.
Three necessary conditions are

$$
\sum_v m_v=3N,\qquad \sum_v m_vv=0,\qquad 0\le m_v\le N,
$$

with integer counts. The last bound follows because a directed
pole occurs at most once in a triple.

## A six-pole record that passes all three checks

Take one count on each of the six axial poles and zero elsewhere.
This gives $N=2$, zero resultant and six distinct activations.

Every balanced selection of axial unit steps must contain an even
number of steps on each axis: a positive step needs a negative
step on that same axis. Its total size must therefore be even.
No three axial unit steps form a balanced event. Since all
nonaxial counts are zero, no admissible triple can be taken from
the record. The record is impossible under the stated preparation.

The obstruction concerns the grouping into events. Global balance
allows a cancellation between poles that cannot belong to the
same admissible triple.

## Exact integer check

Let $M$ be the 26-by-44 pole–triple incidence matrix of step 109.
The precise test is whether $Mh=m$ admits a nonnegative integer
histogram $h$. The distinction between integer and nonnegative
integer solutions can be established here without a fitted rule.

Exact Smith normal form gives 22 unit factors and one factor
of 3 among the nonzero diagonal entries. Thus integer combinations
of the columns form a subgroup of index 3 in the integer lattice
of balanced pole totals. To see which restriction this represents,
observe that every column total is three, while a balanced
opposite pair has total two. The sum of a balanced record modulo
three therefore takes all three residues. Its zero-residue
subgroup already has index 3 and is exactly the integer column
lattice.

Consequently, balance and divisibility of the total by three
guarantee an integer solution if negative event counts are
allowed. Physical event counts must be nonnegative. The six
axial poles give an explicit case where that requirement matters.

## Exhaustive check for one and two events

Enumerate every multiset of $3N$ poles drawn from the 26 directed
sites. Retain the distinct records with zero vector sum, then
apply the per-pole bound. Independently, enumerate every multiset
of $N$ admissible triples, sum their pole counts, and count the
distinct resulting records.

| Events | Balanced records of size $3N$ | Also satisfy $m_v\le N$ | Realizable records |
|---:|---:|---:|---:|
| 1 | 44 | 44 | 44 |
| 2 | 4,027 | 3,954 | 990 |

For two events, the number of unordered pairs of event types with
repetition is $44\times45/2=990$. The enumeration produces 990
distinct records. Thus at this batch size every realizable record
also identifies its unordered pair of events uniquely. Temporal
order is lost. This uniqueness is specific to the checked batch
size; step 109 treats arbitrary counts.

An excluded record tests the complete preparation and readout
assumptions: one balanced triple per event, fixed pole labels
and exact collection. Applying this test to measurements requires
those assumptions to be independently established.
