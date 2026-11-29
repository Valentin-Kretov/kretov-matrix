# 88. Minimum pole-pair readouts for balanced triples

[Single-pair orientation readout](./87-which-pole-pairs-distinguish-orientation.md)

## Two observation tasks

Let $A$ be one of the 44 unordered triples of distinct nonzero
ternary directions whose vector sum is zero. All 13 opposite
pole pairs remain present. Choose a fixed subset of labeled pairs
to read, with a fixed positive end on each.

Each selected pair reports $+$ or $-$ when the corresponding end
belongs to $A$, and $0$ when neither end belongs. A balanced
triple cannot contain both ends of the same pair.

A **reversal test** succeeds when the record of $A$ differs from
the record of $-A$ for every $A$. **Reconstruction** succeeds
when all 44 triples have different records. A reversal test can
therefore succeed even when two unrelated triples look identical.

## Four pairs detect every reversal

Select the four pole pairs in the plane $x=0$. In a balanced
triple, the three first coordinates sum to zero. They must be
either $(0,0,0)$ or a permutation of $(-1,0,+1)$. At least one
direction of the triple therefore lies in the selected plane.
Its pair gives a nonzero reading that changes sign under reversal.

The same argument works for $y=0$ and $z=0$. The exhaustive
check below finds exactly these three successful four-pair
selections and none of smaller size.

## Seven pairs reconstruct the triple

Choose a corner pair, for example the one through $(1,1,1)$.
Read this pair, all three axial pairs, and the three edge pairs
represented by

$$
(1,-1,0),\qquad (1,0,-1),\qquad (0,1,-1).
$$

These are exactly the edge pairs perpendicular to the chosen
corner direction. Their definition is unchanged if the opposite
end of the corner pair is used. The labeled seven-trit records
distinguish all 44 triples.

Coordinate reflections carry this construction to each of the
four corner pairs and preserve balance. These four selections
exhaust the successful seven-pair selections. No selection of
six pairs distinguishes all triples.

## Exhaustive check

Enumerate all three-element subsets of the 26 shell directions
and keep the 44 with zero sum. For each of the $2^{13}=8192$
selections of labeled pole pairs, compute the restricted ternary
record of every retained triple. Test reversal by checking that
every record has a nonzero entry. Test reconstruction by counting
distinct records and requiring 44.

| Pairs read | Selections detecting every reversal | Selections reconstructing every triple |
|---:|---:|---:|
| 0–3 | 0 | 0 |
| 4 | 3 | 0 |
| 5 | 27 | 0 |
| 6 | 113 | 0 |
| 7 | 299 | 4 |
| 8 | 516 | 24 |
| 9 | 504 | 275 |
| 10 | 264 | 246 |
| 11 | 78 | 78 |
| 12 | 13 | 13 |
| 13 | 1 | 1 |

Here $2^{13}$ counts choices of which existing pairs to inspect.
Each observed pair still has three possible readings. The proof
and enumeration concern the information in those readings;
a physical law for acquiring them remains open.
