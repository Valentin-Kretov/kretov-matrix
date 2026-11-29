# Exact Balance Across Thirteen Ternary Pairs

[Thirteen pair readouts](./THIRTEEN_PAIR_READOUT.md) · [Shell geometry](../AXIOMS_AND_POSTULATES.md)

Choose one representative displacement $p_i$ from each of the 13 opposite pairs. Assign the pair a signed imbalance $d_i\in\{-1,0,+1\}$. Its contribution to the resultant is $d_i p_i$. Reversing the representative and the sign together leaves this contribution unchanged.

This calculation tests the equal-unit ternary case. The numeral zero for a pair means equal pole readings; the sites themselves remain present. The calculation assumes no motion, transfer law, or probability distribution.

## 1. Exact count

Let $k$ be the number of pairs with nonzero imbalance. For each $k$, count the assignments satisfying

$$
M=\sum_{i=1}^{13}d_i p_i=(0,0,0).
$$

| Nonzero pairs $k$ | Assignments with $M=0$ |
|---:|---:|
| 0 | 1 |
| 1 | 0 |
| 2 | 0 |
| 3 | 44 |
| 4 | 136 |
| 5 | 276 |
| 6 | 596 |
| 7 | 996 |
| 8 | 1,314 |
| 9 | 1,344 |
| 10 | 656 |
| 11 | 216 |
| 12 | 304 |
| 13 | 0 |
| **Total** | **5,883** |

To obtain the table, start with one empty assignment at resultant zero and count zero. For each new pair with representative $p$, send the count stored at $(M,k)$ to the three entries

$$
(M-p,k+1),\qquad (M,k),\qquad (M+p,k+1).
$$

Add counts whenever entries coincide. After processing all 13 pairs, the sum across all entries is $3^{13}=1,594,323$. Reading the entries at $M=0$ gives the table. Every assignment is counted once, including its global sign reversal whenever the two are distinct.

## 2. The smallest nontrivial balance uses three pairs

One nonzero contribution cannot cancel itself. Two contributions from distinct pairs cannot cancel each other: exact cancellation would put them on the same opposite pair. Three already suffice, as shown by

$$
(1,0,0)+(0,1,0)-(1,1,0)=0.
$$

An independent enumeration of signed triples gives the following breakdown by sorted squared lengths:

| Squared lengths | Balanced three-pair assignments |
|---|---:|
| $(1,1,2)$ | 12 |
| $(1,2,3)$ | 24 |
| $(2,2,2)$ | 8 |
| **Total** | **44** |

This recovers an earlier result by a different route. Each balanced triple contains three distinct steps and admits six traversal orders. Thus the 44 static assignments give $44\cdot6=264$ ordered three-step returns. The same closure relation underlies both counts. A static balance becomes a traversed circuit only when a dynamics supplies the order.

## 3. Why all thirteen unit imbalances cannot balance

Inspect one coordinate, for example $x$. Exactly 18 of the 26 shell sites have a nonzero $x$ coordinate, forming nine opposite pairs. The other four pairs make no contribution along $x$.

If all 13 imbalances are nonzero, each of those nine pairs contributes either $+1$ or $-1$ along $x$. An odd number of unit contributions cannot sum to zero. The same argument applies independently to $y$ and $z$. Thus with all 13 imbalances active, every component of $M$ is an odd integer.

The table shows that the bound is sharp: full vector balance with twelve nonzero pairs occurs in 304 assignments. This conclusion depends on equal unit disbalances. Allowing unequal magnitudes changes the problem.

## 4. What a central zero can mean

A zero resultant is compatible with one fully pair-balanced assignment and 5,882 assignments with internal directional differences. These numbers count states, not physical frequencies. A law of evolution could visit only a small subset of them.

For a dynamic Active Zero, the next discriminating question is whether transitions can carry one balanced assignment into another while preserving the resultant at every update. The minimum three-pair relation above already specifies the smallest possible departure from the fully pair-balanced state that ends with exact global balance. Whether the Matrix can execute that coordinated change is a question for its local dynamics.
