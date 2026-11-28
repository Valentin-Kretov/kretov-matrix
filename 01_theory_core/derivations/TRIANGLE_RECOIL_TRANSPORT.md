# Periodic Recoil Balance on the Three Triangle Links

[Collision vector balance](./COLLISION_VECTOR_BALANCE.md) · [Paired circulation seed](./PAIRED_CIRCULATION_SEED.md)

Can the lattice balance the recoil at each vertex over one complete pulse circuit using only the three links of that circuit? The answer depends on what each link can transport. With longitudinal vector exchange, the balance equations have a unique solution.

## 1. Recoil accumulated at each vertex

Let the collision occur at $x$, with $A=x-u$ and $B=x-v$. The equal incoming pulses have edge-class steps satisfying $|u|^2=|v|^2=2$ and $u\cdot v=1$. Use the directional units of the preceding derivation. The recoil assigned to a site is the negative of the change in the pulse step vectors at that site.

Over one circuit, the accumulated recoils are

$$
R_x=2u+2v,\qquad R_A=-4u+2v,\qquad R_B=2u-4v.
$$

Their sum vanishes. For each site to recover its initial stored vector, the **net outward transfer** from that site over the same period must equal its own recoil.

## 2. Solve for the link transfers

Write $J_{ij}$ for the signed vector transferred from site $i$ to site $j$, integrated over one period, with $J_{ji}=-J_{ij}$. At site $i$ the change in storage is

$$
\Delta L_i=R_i-\sum_j J_{ij}.
$$

Assume that exchange occurs only on $xA$, $xB$, and $AB$, and that each $J_{ij}$ is parallel to its link. The two links leaving $x$ are parallel to $u$ and $v$. Since these vectors are independent, the balance at $x$ fixes both transfers:

$$
J_{xA}+J_{xB}=2u+2v
\quad\Longrightarrow\quad
J_{xA}=2u,\qquad J_{xB}=2v.
$$

At $A$, antisymmetry gives $J_{Ax}=-2u$. The remaining transfer is fixed by the balance at $A$:

$$
J_{AB}=R_A-J_{Ax}=-2u+2v.
$$

This vector is parallel to $B-A=u-v$, as required. The last site provides an independent sign check:

$$
J_{Bx}+J_{BA}=-2v+(2u-2v)=2u-4v=R_B.
$$

All three results have one expression. For an oriented link with displacement $d_{ij}=j-i$,

$$
J_{ij}=-2d_{ij}.
$$

The minus sign specifies the vector component carried across the oriented link. Reversing the bookkeeping orientation reverses both $J_{ij}$ and $d_{ij}$. It does not assign a negative amount to either pulse.

## 3. Check in ternary coordinates

Take $u=(1,1,0)$ and $v=(1,0,1)$. Summing the two outward link transfers at each site gives:

| Site | Net outward vector over one circuit | Required recoil |
|---|---|---|
| $x$ | $(4,2,2)$ | $(4,2,2)$ |
| $A$ | $(-2,-4,2)$ | $(-2,-4,2)$ |
| $B$ | $(-2,2,-4)$ | $(-2,2,-4)$ |

Thus every site can recover its initial stored vector at the end of the period. If the pulse momentum on step $d$ is later identified as $p\,d/\sqrt{2}$, every recoil and transfer in this document acquires the same factor $p/\sqrt{2}$.

## 4. Why the longitudinal condition matters

If arbitrary vector transfers are permitted, add any fixed vector $h$ around the directed circuit $x\to A\to B\to x$. At every vertex one added contribution enters and one leaves. All three storage balances remain unchanged. Requiring each added contribution to be parallel to its own link forces $h$ to be parallel to two nonparallel sides, hence $h=0$. This removes the ambiguity without fitting a coefficient.

## 5. What remains to be derived

The calculation fixes an integrated transfer **per circuit**. It does not determine when a transfer leaves one vertex, when it reaches the next, or which lattice variable carries it. A local dynamical law must produce these exchanges from information available at each update and account for any vector temporarily stored in transit.

The test for such a law is precise: after one cycle, sum its transfers on each oriented link and compare them with $-2d_{ij}$. Then check the instantaneous site and in-transit records. Agreement of period totals establishes recoil balance for the tracked vector. Recurrence of the complete lattice state requires every additional state variable to return as well.
