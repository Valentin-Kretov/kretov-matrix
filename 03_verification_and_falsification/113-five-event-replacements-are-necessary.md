# 113. Some pole records require a five-event replacement

[Integer basis for invisible event differences](./112-integer-basis-for-invisible-event-differences.md)

## Exact question

An event is one of the 44 balanced triples of distinct directed
poles. A history is a multiset of events. Its record consists of
the 26 separate pole counts. Throughout a replacement, event
multiplicities must remain nonnegative and the record must stay
fixed.

For a batch of five events, two distinct histories with the same
record admit a single replacement of size at most four exactly
when they share an event. Keeping one shared event leaves at most
four to replace. Conversely, any replacement of at most four
leaves at least one of the original five events in place.

This gives a direct connectivity test. For each record, make
one vertex per history and join two vertices if they share an
event type. The connected components describe exactly which
histories can be reached by successive replacements of size
at most four.

## Enumeration

Enumerate all nondecreasing five-tuples of event-type numbers.
Repetitions are allowed. Group the tuples by their exact pole
counts, then find the connected components within each group.

| Histories per record | Component sizes | Number of records |
|---:|---|---:|
| 1 | 1 | 1,596,248 |
| 2 | 2 | 55,388 |
| 3 | 3 | 1,208 |
| 2 | 1 and 1 | 828 |

The group counts sum to 1,653,672 distinct records. Weighting
each group by its number of histories recovers the independent
multiset count:

$$
1{,}596{,}248 + 2(55{,}388+828) + 3(1{,}208)
=1{,}712{,}304=\binom{48}{5}.
$$

## A reproducible five-event witness

Use the numbering of step 112. List the 26 nonzero ternary
vectors lexicographically with $-1<0<1$, numbering from one.
Generate their three-element combinations in lexicographic order,
retain those with zero vector sum, and number the retained
events from 1 through 44.

Consider the following two histories of event numbers:

- A: `1, 6, 11, 14, 19`
- B: `2, 5, 10, 13, 21`

Their common record has count two on pole `14`, count one on
each pole in the list below, and zero elsewhere:

`1, 2, 3, 4, 5, 12, 15, 16, 21, 22, 23, 24, 25`

The counts sum to 15, as required for five triples. To verify
uniqueness of these two explanations independently of the full
enumeration, discard every event using a zero-count pole.
Exactly 11 event types remain. Enumerating their
$\binom{15}{5}=3003$ five-event multisets and comparing the
sorted pole lists with the target record returns exactly A and B.

A and B have disjoint event-type supports. No replacement
of size at most four connects them directly. The absence of a
third history rules out an indirect path at the same pole totals.

## Scope

Five is both necessary and sufficient as a maximum replacement
size for batches of at most five events. Sufficiency follows
because the entire batch may be replaced. The witness establishes
necessity. For arbitrary batch sizes the result gives a lower
bound of five; the general connectivity threshold remains open.

A replacement relates two mathematical explanations of one
record. Interpreting it as a physical transition would require
a law for how events can reorganize.
