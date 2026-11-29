# 126. A widening first-arrival front on an active phase background

[Transmission on structured backgrounds](./125-phase-transmission-on-an-active-pattern.md)

## Preparation and observable

Keep the 26-neighbor graph, synchronous schedule and reversible
two-layer rule of step 123. At each node the selector returns
the most frequent neighboring phase; a tie returns the node's
own current phase.

Use the exact background $b_{x,y,z}(t)=t+x-y$ modulo three.
At time zero shift only the origin by $s\in\{-1,+1\}$.
Keep the previous layer on the background. A reading is the
difference from the unperturbed run at the same node and update.

## First-arrival theorem

For every integer $n\ge1$ and $-n\le z\le n$, the first
deviation at each of the sites

$$
(n,n,z),\qquad (-n,-n,z)
$$

occurs at update $n$ and equals $s$. Thus at least $4n+2$
distinct sites receive their first deviation at that update.

To prove the positive-index case, note that one transfer changes
each index by at most one. Neither stored local layer at $(n,n,z)$
can have been disturbed before the update that produces time $n$.
At time $n-1$, the only neighbors that could carry a deviation
have first and second indices both equal to $n-1$. Their third
index lies in

$$
\{z-1,z,z+1\}\cap[-(n-1),n-1].
$$

This set contains one, two or three indices. At $n=1$ it contains
only the seeded origin. Inductively all these predecessors carry
the shift $s$. Their background phase at time $n-1$ equals that
of the receiving site at that time, since $x-y=0$ throughout.

Let $r$ be the number of these predecessors. Before perturbation,
the receiver sees eight neighbors at its own background phase
and nine at each other phase. After perturbation the three counts,
ordered as background, background plus $s$, background minus $s$,
are

$$
8-r,\qquad 9+r,\qquad 9.
$$

The selector therefore shifts by $s$. Both local memory inputs
still agree with the reference run, so the outgoing update
differs by exactly $s$. This proves the induction. For negative
first and second indices the predecessor argument runs with
both index increments reversed; the same phase count applies.

## Full-network check and wake measurement

Simulate both seed signs on a periodic 33-by-33-by-33 graph.
Use the actual neighbor counts and both stored layers at every
update. The period accommodates the background. Through update
15 the causal box of the seed is disjoint from its periodic
copies, so the measured support counts agree with the infinite
graph for this observation window.

| Update | Guaranteed first arrivals on the two rows | All sites with nonzero current deviation |
|---:|---:|---:|
| 1 | 6 | 18 |
| 3 | 14 | 217 |
| 6 | 26 | 1,378 |
| 10 | 42 | 5,796 |
| 15 | 62 | 18,631 |

The last column was identical for the two seed signs. All 1,020
predicted row readings across the two runs agreed with the
theorem. At the origin the deviation was $-s$ at every measured
update from 1 through 15. Its persistence beyond this window
remains open.

The growing lower bound rules out a uniformly bounded support
for the current phase disturbance in this preparation. A phase
deviation count is an observable of the comparison between two
runs. Assigning energy or a physical propagation speed requires
a corresponding internal measurement rule.
