# 76. What the shared-pole split fixes at one axial contact

[Directional memory test](./DIRECTIONAL_MEMORY_TEST.md) ·
[Axioms and postulates](../01_theory_core/AXIOMS_AND_POSTULATES.md)

## The statement under test

In the manuscript section «Что происходит с энергией при слиянии»,
an impulse reaching a pole shared by two cells splits. Part returns
to the first core. Part passes to neighboring sites of the second
cell. The manuscript then describes a counterpulse from the second
core through the same pole.

These statements concern two distinct arrivals at the pole. The
calculation below follows the impulse from the first core through
its first encounter with the shared pole. Accounting for the
counterpulse would require the response of the second core as well.

## One contact in ternary coordinates

Let $e=(+1,0,0)$. Place the first core at $O=(0,0,0)$, the shared
pole at $G=e$, and the second core at $C=2e$. The offset of $G$
from $O$ is $+e$ and its offset from $C$ is $-e$.
Thus the same pole belongs to the facing shells of both cells.

Normalize the quantity arriving at $G$ from $O$ to one.
Its incoming displacement is $+e$. At $G$, displacement $-e$
leads back to $O$, while $+e$ leads directly to $C$.
Write $r$ for the share sent directly back to $O$.

Under the manuscript's split, interpreted as additive nonnegative
shares of this incoming quantity, some quantity returns and some
reaches a different destination. Consequently,

$$
0<r<1.
$$

The quantity $1-r$ counts all other destinations together.
Only part of it need travel directly to $C$.

## Two existing rules at the same pole

Apply the two controls from the directional memory test to this
particular arrival. The first divides equally over the 26 shell
directions. The second divides equally over directions in the
incoming radial class. An axial arrival has six axial directions
available under the second rule.

| Rule at $G$ | Back to $O$ | Directly to $C$ | All other destinations |
|---|---:|---:|---:|
| Equal over the full shell | $1/26$ | $1/26$ | $24/26$ |
| Equal within the incoming axial class | $1/6$ | $1/6$ | $4/6$ |

Both rules also send a positive share to a shell site of the second
cell other than the shared pole. For example, the lateral move
$(0,+1,0)$ from $G$ ends at $(1,1,0)$. Its offset from $C$ is
$(-1,+1,0)$, a shell position. This move receives $1/26$ under
the first rule and $1/6$ under the second.

The two rows therefore meet the stated split at this contact and
give different values of $r$. Even equality of the two core-directed
shares, if imposed here, would leave both rows admissible.

## What this establishes

The qualitative split excludes zero return and complete return for
the tagged arrival. It leaves the numerical share undetermined.
The two examples witness that ambiguity. They establish neither a
lower bound of $1/26$ nor an upper bound of $1/6$.

Here $1/6$ is conditional on arrival along the chosen axis.
The value $3/26$ in the directional memory test averages the return
over all 26 equally weighted incoming directions. The two quantities
answer different questions.

A relation connecting the incident direction to the lateral response
could distinguish the rows. For instance, an outgoing edge direction
receives a positive share under full-shell division and zero under
axial-class division. Deriving either outcome for the specified
contact would impose a new test on the dynamics. The split passage
alone leaves that outcome open.
