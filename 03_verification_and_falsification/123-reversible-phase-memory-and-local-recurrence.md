# 123. Reversible phase memory and a localized six-update recurrence

[Phase winding and the memoryless control](./122-phase-winding-update-and-synchronization-control.md)

## Candidate rule

Each node retains its current and previous cyclic phase. Let
$m_i(t)$ be the most frequent current phase among its 26 neighbors.
If the maximum is tied, use the node's current phase. On a common
synchronous schedule, update all nodes by

$$
\phi_i(t+1)=m_i(t)+\phi_i(t)-\phi_i(t-1)\pmod 3.
$$

The extra retained state is one trit per node. The rule uses
adjacency and relative phase increments. It treats permutations
of the neighbors equally and commutes with a common cyclic shift
of both stored phase layers. It is a proposed update for testing.

## Exact reversibility

Given the current and next layers, the current layer determines
every $m_i(t)$, including tie outcomes. Recover the previous layer by

$$
\phi_i(t-1)=m_i(t)+\phi_i(t)-\phi_i(t+1)\pmod 3.
$$

Thus the two-layer update is one-to-one and has an explicit inverse.
This establishes information retention in the full state. No energy
observable or energy conservation law has been assumed.

## Sparse disturbances on an active background

Take a synchronized background $b(t)=b(0)+t\bmod 3$. It is an
exact solution. At time zero, shift at most 12 nodes by arbitrary
nonzero trits and leave the previous layer on the background.
Write $e_i(t)=\phi_i(t)-b(t)$ modulo three.

Whenever deviations are confined to those nodes, every neighborhood
contains at least 14 background phases. Thus $m_i(t)=b(t)$ at
every node and

$$
e_i(t+1)=e_i(t)-e_i(t-1)\pmod 3.
$$

Outside the prepared set both initial deviations vanish, so the
recurrence keeps them zero. This closes the induction: the sparse
support bound holds at every update. For a prepared site with
$e_i(-1)=0$ and $e_i(0)=s\ne0$, the deviations at times 0 through
5 are

$$
s,\ s,\ 0,\ -s,\ -s,\ 0.
$$

The ordered pair of deviations returns at time 6 with no earlier
return. The background phase has period three, so the absolute
two-layer state also returns at time 6. The same reasoning applies
to other placements whenever the background remains the strict
local majority throughout.

## Winding and arrival

For two adjacent sites prepared with opposite shifts, the initial
winding triangles identified in step 121 recur at the same sites.
Their winding values follow $W,W,0,-W,-W,0$. At times 2 and 5
the current phase layer agrees with the background everywhere;
the stored previous layer still distinguishes the preparation.

No initially undisturbed node registers any phase deviation in
this experiment. The update therefore supports local recurrence
without a finite phase-arrival time at a neighboring probe for
these preparations.

## Verification and limits

All nine possible ordered pairs of local deviations under the
sparse recurrence decompose into one state of period one, two
states of period two and six states of period six. The stated
preparation belongs to the period-six orbit.

An independent synchronous simulation on a periodic 7-by-7-by-7
graph updated all 343 nodes from their actual 26 neighbor phases.
It tested both single-site shifts and every combination of a
neighbor displacement and two nonzero shifts, for 106 preparations.
All twelve updated layers per preparation matched the formula.

The result is a localized periodic orbit under the specified
initial conditions. Robustness to disturbances that change a
local majority, propagation from larger preparations and an
internal realization of the synchronous schedule remain open.
