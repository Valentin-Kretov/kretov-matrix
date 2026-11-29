# What the center can recover from 26 relative readings

## One center, zero self-reading, 26 measured relations

The cell contains one distinguished center and 26 labeled shell sites.
Counting the center gives one. Reading its phase relative to itself
gives zero. The center-to-shell count ratio is $1/26$.
The notation **0–26** identifies the observation structure.

Let $c$ be the center phase and let $p_i$ be the phase of shell
site $i$ at the same tick. All phase arithmetic is modulo three,
with representatives $\{-1,0,+1\}$. The observer records

$$
r_i=p_i-c,\qquad i=1,\ldots,26.
$$

The labels matter. The observer retains which site produced each
reading, including which readings belong to opposite ends of an axis.

## What one snapshot determines

For any two shell sites $i$ and $j$,

$$
p_j-p_i=r_j-r_i.
$$

Thus 26 center-relative readings determine every pairwise phase
difference in the cell. A change of focus to site $i$ can be
computed from this record for every site observed in common.

Exactly one trit of phase information remains unspecified.
To see this, fix a reading vector $r$. For each of the three
possible center phases $c$, there is exactly one compatible
assignment to the shell:

$$
p_i=c+r_i.
$$

These three complete configurations differ by a common phase shift.
Conversely, if two complete configurations have the same readings,
then $p'_i-p_i=c'-c$ at every shell site. A common shift is the
only ambiguity.

| Domain | Exact count |
|---|---:|
| Unrestricted phase assignments to 27 positions | 7,625,597,484,987 |
| Distinct labeled relative snapshots | 2,541,865,828,329 |
| Complete assignments per relative snapshot | 3 |

These counts apply to unrestricted snapshots. A dynamical rule
may select a smaller set of reachable configurations.

## A change of the center can look like a change of the shell

Start both trials from the same complete configuration.
Keep the observation site and its shell labels fixed.

| Trial | Change applied | New reading at site $i$ |
|---|---|---|
| A | Advance the center phase by one | $p_i-(c+1)=r_i-1$ |
| B | Retard every shell phase by one | $(p_i-1)-c=r_i-1$ |

Even an observer retaining the full labeled snapshot **before and
after** the change obtains identical records in the two trials.
This holds for any initial phases, including an asymmetric shell.
The identity concerns a phase change at a fixed center. Moving
the observation site to another position is a separate operation.

This gives a practical test for a proposed law of motion. Specify
the full initial state, including any memory used by the law.
Apply the two changes above and evolve both trials under that law.
If a later internal reading differs, identify the first tick and
the state variable responsible. If the changes produce complete
states related by a common shift and the law preserves that
symmetry, their relative readings will agree at every later tick.

## Independent finite check

The proof applies to all 27 positions. As a separate implementation
check, all 531,441 configurations of a smaller cell with one center
and 11 labeled shell sites were enumerated. They produced 177,147
distinct relative snapshots. Every snapshot occurred exactly three
times. Both nonzero center shifts were checked against the opposite
shell shifts, with zero mismatches.

## Meaning for the 0–26 model

A zero self-reading is compatible with a changing center phase.
The 26 readings retain the entire pattern of phase differences
within the cell. Their evolution can reveal that an observation
changed while leaving its cause underdetermined. Any physical
interpretation that assigns the change specifically to the focus
must identify the additional internal observation that distinguishes
the competing histories.
