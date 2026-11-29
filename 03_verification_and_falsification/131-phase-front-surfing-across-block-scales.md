# 131. Can a focus ride a phase front across block scales?

[Exact first-arrival front](./126-widening-first-arrival-front.md) ·
[Local loop readout](./127-local-loop-readout-of-the-phase-front.md) ·
[Block phase rule](./128-block-phase-and-dynamical-closure.md)

## Two operational tests

Use the active background $b(x,y,z,t)=t+x-y$ modulo three.
At time zero shift the origin by $s=+1$ or $s=-1$, retaining
the synchronized phase increment in the unperturbed preparation
and leaving the perturbed site's previous layer untouched.

For front tracking, ask whether successive neighboring sites
carry the same signed first arrival. For scale transfer, ask
whether a recursively read block reports that sign when the
front reaches its center. These tests use the same network run.

## Exact front tracking

At $P_n=(n,n,0)$ the first deviation is $s$ at update $n$.
This follows from the first-arrival theorem for all $n\ge1$.
Sampling $n=3^k$ therefore preserves the signed arrival at
central sites at every such scale. The construction specifies
a path available to a tracking focus. A mechanism that chooses
this path from the widening front is a separate requirement.

## Recursive block test

Let $C_0$ read one site. To obtain $C_k$, subdivide an aligned
block of side $3^k$ into 27 equal children, read each by
$C_{k-1}$, and return the uniquely most frequent child phase.
At a tie return the central child's reading. Use the block
centered at $P_{3^k}$.

Read the unperturbed block by the same rule and subtract its
phase modulo three. At level one the reference block contains
nine sites of each phase, so the center resolves the tie.
Aligned child centers differ by multiples of three and have
equal background phases. The level-two reference therefore
also equals the phase of its central site.

## Results

Update both phase layers on a periodic graph of side 27 with
the microscopic rule of step 123. Observe updates 0 through 9.
For both seed signs the reference-subtracted readings were:

| Observation | Level one | Level two |
|---|---|---|
| Center arrival time | 3 | 9 |
| Center deviation at arrival | $s$ | $s$ |
| Recursive block deviation at center arrival | $s$ | $0$ |
| Earliest nonzero block deviation within the run | 2 | None through 9 |

As a first-level check, at update 3 the 27 sites in the block
centered at $(3,3,0)$ have phase counts $(3,15,9)$ for a positive
seed and $(3,9,15)$ for a negative seed, in residue order 0, 1, 2.
The unperturbed counts are $(9,9,9)$ and its central phase is zero.
At level two the calculation aggregates child readings, so a
single histogram over all 729 sites would test a different rule.

## Scope

Tracking a signed microscopic arrival succeeds indefinitely on
this path. Recursive phase readout fails to reproduce that sign
at the second tested center-arrival time. The calculation leaves
open a later level-two response and other block observables.
A scale-transfer claim requires a readout and timing convention
fixed across levels, together with a rule for how the focus
selects and follows the observed front.
