# Testing Whether Local Transfer Retains the Incoming Direction

[Channel overlap and reversal](./CHANNEL_OVERLAP_AND_REVERSAL.md) · [Two-transfer return bound](./TWO_TRANSFER_RETURN_BOUND.md) · [Closed paths and circulation](../01_theory_core/derivations/CLOSED_PATHS_AND_CIRCULATION.md)

An equal pooled output can arise from different local transfer rules. To test whether the incoming direction affects the next transfer, preserve the association between the incoming and outgoing displacements at the same site.

## 1. Record ordered pairs at one site

Fix a site $p$ and use the same lattice axes in every trial. Prepare the same initial state at $p$, then send one isolated pulse of fixed quantity from $p-u$ to $p$. Here $u$ is the displacement **along which the pulse traveled**. An immediate return to its source has outgoing displacement $-u$.

Let $K(v\mid u)$ be the fraction of that pulse sent from $p$ to $p+v$. Repeat the trial for each of the 26 possible incoming displacements. Each row of the resulting table describes the response to one controlled input. For complete conservative outward transfer,

$$
\sum_{v\in S}K(v\mid u)=1
\quad\text{for each }u\in S.
$$

Check this normalization against the independently measured incoming quantity. Record retained or missing quantity separately. Normalizing every row by its detected output would hide a loss that depends on the incoming direction.

## 2. Exact diagnostic for incoming-direction dependence

With equal weight assigned to each controlled input, define the pooled output and the row variation by

$$
\bar q_v=\frac1{26}\sum_{u\in S}K(v\mid u),
\qquad
D=\frac1{26}\sum_{u\in S}\sum_{v\in S}
\bigl(K(v\mid u)-\bar q_v\bigr)^2.
$$

Every term in $D$ is nonnegative. For exact records, $D=0$ precisely when all 26 rows are identical. The common row can itself be nonuniform. Equal division among all channels requires the additional condition $\bar q_v=1/26$ for every $v$.

The table characterizes the response at the prepared state and pulse quantity. It leaves open how the node responds to simultaneous arrivals, a different internal state, or a different pulse quantity. No superposition rule for those cases is assumed.

## 3. A control case with uniform pooled output

Write $k(v)=v_x^2+v_y^2+v_z^2$. The three shell classes have sizes $m_1=6$, $m_2=12$, and $m_3=8$. As a diagnostic example, assign an incoming pulse equally among the outgoing channels with its own value of $k$:

$$
K(v\mid u)=
\begin{cases}
1/m_{k(u)}, & k(v)=k(u),\\
0, & k(v)\ne k(u).
\end{cases}
$$

This rule retains the incoming radial class while treating every direction within that class equally. For any fixed outgoing direction in a class of size $m$, exactly $m$ input rows contribute $1/m$ each. Pooling all 26 rows therefore gives $\bar q_v=1/26$ for every direction.

| Incoming class | Input directions | Conditional share sent back to the source | Contribution to return under equal first transfer |
|---|---:|---:|---:|
| Face | 6 | $1/6$ | $(6/26)(1/6)=1/26$ |
| Edge | 12 | $1/12$ | $(12/26)(1/12)=1/26$ |
| Vertex | 8 | $1/8$ | $(8/26)(1/8)=1/26$ |

The full table also gives an exact check on the diagnostic. Each of the $m$ rows in a class has squared entries summing to $1/m$. Summing over all rows gives one unit per class, hence three units overall. Subtracting the squared pooled shares yields

$$
D=\frac{3}{26}-\sum_{v\in S}\bar q_v^2
=\frac{3}{26}-\frac{1}{26}
=\frac{1}{13}.
$$

## 4. Connection to a return measurement

Suppose the first transfer sends $1/26$ along each $u$ and each receiving site implements the tested response under the same preparation and incoming quantity. The total fraction returning on the second transfer is

$$
P_2=\frac1{26}\sum_{u\in S}K(-u\mid u).
$$

Independent equal division at every arrival gives $P_2=1/26$. The class-preserving control gives $P_2=3/26$. Both give the same pooled output in every direction. The difference arises entirely from the pairing between an arrival and its successor.

A return measurement samples only the 26 reversal entries of the table. The full direction-resolved record also captures forward transmission and turns. For the proposed circulation mechanism, those turns are the relevant entries to examine next: a triangular route requires three specific changes of direction in succession.
