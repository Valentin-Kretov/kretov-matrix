# Minimum Return After Two Transfers

[Two-transfer route count](../01_theory_core/derivations/RETURN_AFTER_TWO_AND_THREE_TRANSFERS.md) · [Three-return weight test](./THREE_RETURN_WEIGHT_TEST.md) · [Verification protocols](./VERIFICATION_PROTOCOLS.md)

Launch one unit at the origin. Let $P_2$ be the fraction found back at the origin after exactly two transfers. Under a repeatable transfer rule with equal shares in opposite directions, $P_2$ measures the total squared departure from equal channel allocation.

## 1. Conditions of the test

For each displacement $v$ in the ternary shell $S$, let $q_v$ be the fraction sent along that displacement. Assume:

1. The entire incoming quantity is distributed among the 26 shell channels, with $q_v\geq 0$ and $\sum_{v\in S}q_v=1$.
2. At every visited site, the same fractions apply in the same lattice coordinates, independently of the incoming direction. Contributions add at the receiver.
3. Opposite channels receive equal shares, $q_{-v}=q_v$.

The third condition concerns 13 opposite pairs. Different pairs may carry different shares, including pairs within the same radial class. The existence of an opposite site is geometric. Equality of the two transferred shares is a condition on the dynamics.

## 2. Exact return bound

A portion sent first along $v$ can return on its second transfer only along $-v$. Its contribution at the origin is $q_v q_{-v}$. Summing the 26 possible outward choices and applying opposite-channel equality gives

$$
P_2=\sum_{v\in S}q_vq_{-v}=\sum_{v\in S}q_v^2.
$$

Since the shares sum to one, expanding their squared deviations from $1/26$ gives the identity

$$
P_2-\frac{1}{26}
=\sum_{v\in S}\left(q_v-\frac{1}{26}\right)^2.
$$

Every term on the right is nonnegative. Consequently, $P_2\geq 1/26$, with equality precisely when every channel carries $1/26$. The excess quantifies the overall departure from equal division. Its value alone does not locate the channels responsible.

## 3. Exact diagnostic example

Consider an allocation that sends one third of the unit to each radial class. Each of the 6 face channels then carries $1/18$, each of the 12 edge channels $1/36$, and each of the 8 vertex channels $1/24$. This allocation preserves opposite-channel equality and the full unit transfer. It gives

$$
P_2
=6\left(\frac1{18}\right)^2
+12\left(\frac1{36}\right)^2
+8\left(\frac1{24}\right)^2
=\frac1{24}.
$$

The excess above the equal-channel prediction is $1/24-1/26=1/312$. Thus a detector at the origin can distinguish these two allocations by integrating the complete two-transfer return, even though both allocations have zero mean displacement.

## 4. Why opposite-channel equality matters

If all the outgoing quantity follows one displacement $v$ at every site, then $q_v=1$ and $q_{-v}=0$. After two transfers the entire unit is at $2v$, giving $P_2=0$. This example satisfies normalization and uses a translation-invariant, memoryless rule. It violates opposite-channel equality and shows exactly where the lower bound loses its force.

## 5. Measurement and interpretation

Normalize the returned quantity by an independent reading of the launched amount. Isolate contributions that have completed exactly two transfers. Under the common-speed, zero-waiting-time hypothesis, the two-link return times are $2\tau$, $2\sqrt{2}\tau$, and $2\sqrt{3}\tau$, where $\tau$ is the axial travel time. All three classes contribute to $P_2$. A time-resolved measurement must also account for the nearby three-link arrival identified in [Return-time identifiability](../01_theory_core/derivations/RETURN_TIME_IDENTIFIABILITY.md).

For exact data satisfying the stated conditions, a return above $1/26$ establishes unequal channel shares. A return below $1/26$ is incompatible with those conditions taken together. For measured data, propagate the uncertainty in both the returned and launched amounts before drawing either conclusion. If a site retains directional memory, the return share on the second step depends on the first step and requires its own measurement.
