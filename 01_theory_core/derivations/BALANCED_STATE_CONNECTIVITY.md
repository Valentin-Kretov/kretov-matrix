# Connectivity of the Balanced Ternary States

[Exact ternary balance](./EXACT_TERNARY_BALANCE.md) · [Thirteen pair readouts](./THIRTEEN_PAIR_READOUT.md)

A zero resultant permits 5,883 assignments of the thirteen pair imbalances. Counting these assignments leaves a dynamical question open: are some separated from the fully pair-balanced state by a barrier that requires a nonzero resultant? The answer depends on which changes one update permits.

## 1. Define a minimal balanced update

Choose one representative $p_i$ from each opposite shell pair. Write the current state as $d=(d_1,\ldots,d_{13})$, with $d_i\in\{-1,0,+1\}$ and resultant

$$
M(d)=\sum_{i=1}^{13}d_i p_i.
$$

In one elementary update, three distinct entries change by a single unit each. An entry may move between $-1$ and $0$, or between $0$ and $+1$, in either direction. Direct jumps from $-1$ to $+1$ are excluded. An increment $\delta$ is admitted when

$$
\sum_{i=1}^{13}\delta_i p_i=0,
\qquad
d_i+\delta_i\in\{-1,0,+1\}\quad\text{for every }i.
$$

The three signed increments are applied in the same update. Enumerating all triples of distinct pairs and all sign choices gives 44 increment patterns. This list is fixed by the shell geometry. Every pattern that fits the current state is retained, with no ranking or transition weight.

Three is minimal under this update convention. One signed shell displacement is nonzero. Two signed displacements can cancel only if they belong to the same opposite pair, whereas a state update counts each pair once.

## 2. Exhaustive reachability result

Start at $d=(0,\ldots,0)$. For every reached state, apply each of the 44 increment patterns that keeps all entries within the ternary alphabet. Record each newly reached state in the next distance layer. Breadth-first traversal gives the minimum number of updates from the starting state.

| Minimum updates from the fully pair-balanced state | Distinct states |
|---:|---:|
| 0 | 1 |
| 1 | 44 |
| 2 | 470 |
| 3 | 1,692 |
| 4 | 2,376 |
| 5 | 1,140 |
| 6 | 160 |
| **Total** | **5,883** |

Each generated update preserves $M=0$. The number reached equals the independent count of all admissible zero-resultant states. Every state is therefore reachable. Every transition also admits its reverse, so any two balanced states can be connected through balanced states.

Six is the maximum distance **from the fully pair-balanced state**. The calculation does not establish that six updates suffice between every pair of states.

## 3. Reproduction procedure

1. Generate all nonzero triples in $\{-1,0,+1\}^3$. Keep the lexicographically greater member of each opposite pair as its representative.
2. For each choice of three representatives, enumerate their eight signed unit increments. Keep the patterns with zero vector sum.
3. Put the all-zero state in a queue and assign it distance zero.
4. Remove one state from the queue. For each retained pattern, add its increments. Discard a candidate if any coordinate leaves the ternary alphabet. For each previously unseen candidate, record the predecessor's distance plus one and append it to the queue.
5. Continue until the queue is empty. Count the states in each distance layer.

As a separate graph check, counting valid neighbors at every reached state gives 46,748 undirected transitions after division by two. The number of available moves ranges from 7 to 44 per state. Thus under this convention, even the states with the fewest possible continuations have several.

## 4. Physical scope

Consider the three contributions $(1,0,0)$, $(0,1,0)$, and $-(1,1,0)$. Their sum is zero. Applying them together takes the fully pair-balanced state to a different balanced state. Applying them one at a time produces a nonzero resultant after the first increment, regardless of the chosen order.

This distinction concerns what counts as an observable update. A measurement made only at the end of a coordinated change sees exact balance. A finer record could reveal intermediate exchange. The connectivity calculation alone cannot decide which description applies to the Matrix.

The result establishes that internal reconfiguration can preserve the central resultant at every recorded update across the entire tested state space. It supplies no rate, preferred route, spontaneous first move, or physical mechanism synchronizing three pairs. Those require a local state or interaction that distinguishes the available continuations.
