# Two-Link Memory and Exact Triangle Closure

[Cubic symmetry and the choice of a turn](./CUBIC_SYMMETRY_AND_TRIANGLE_TURNS.md) · [Retention on an oriented triangle](./TRIANGLE_CIRCULATION_GAIN.md) · [Ternary period and the proposed cell cycle](./TERNARY_PERIOD_AND_CELL_CYCLE.md)

Suppose a pulse reaches site $x$ after two successive displacements $u$ and $v$, in that order. Its last three positions were $x-u-v$, $x-v$, and $x$. Which outgoing displacement would take it directly back to the first of those positions?

## 1. The unique closing displacement

A candidate displacement $w$ closes the route precisely when

$$
x+w=x-u-v.
$$

Thus $w=-u-v$. A one-link closure exists exactly when this vector belongs to the shell $S=\{-1,0,+1\}^3\setminus\{(0,0,0)\}$.

For an equilateral edge-class turn, $|u|^2=|v|^2=2$ and $u\cdot v=-1$. Consequently,

$$
|u+v|^2=2+2+2(-1)=2.
$$

An integer triple of squared length two has two entries of magnitude one and one zero. Hence $w$ is an allowed edge-class displacement. All three links have the same length, and the pair $(v,w)$ again satisfies the original turn condition because $v\cdot w=-1$. The same construction can therefore be applied at the next site.

## 2. A conditional update with exact state return

Take the state to be $(x;u,v)$ on the domain of equilateral edge-class turns. Consider the following candidate routing rule: send the whole tracked pulse along the unique closing displacement, discard the oldest displacement, and append the new one. Then

$$
U(x;u,v)=(x+w;\,v,w),\qquad w=-u-v.
$$

| Completed updates | Position | Ordered memory | Next displacement |
|---:|---|---|---|
| 0 | $x$ | $(u,v)$ | $w$ |
| 1 | $x+w$ | $(v,w)$ | $u$ |
| 2 | $x+w+u=x-v$ | $(w,u)$ | $v$ |
| 3 | $x$ | $(u,v)$ | $w$ |

The three vertices are distinct, so the state has shortest period three. For example, the pair $u=(-1,1,0)$ and $v=(0,-1,1)$ produces $w=(1,0,-1)$. The same update applies to every admissible pair without naming any vertex or choosing a preferred coordinate plane.

## 3. Why the cube retains its symmetry

For every coordinate permutation or sign change $g$ that preserves the cube,

$$
-(gu+gv)=g(-u-v).
$$

Transforming the state therefore transforms the selected outgoing link in exactly the same way. The local rule respects the full cubic symmetry. The particular incoming history supplies the orientation of the orbit.

The one-link bound of $1/64$ used a response conditioned only on the most recent displacement. With the pair $(u,v)$ available, four arrivals sharing the same last displacement can carry different preceding displacements. Those histories distinguish the four candidate turns. Under the conditional rule above, the retention on the selected triangle is one.

## 4. A direct test of the proposed memory

Prepare two arrivals with the same last displacement $v=(0,-1,1)$, the same pulse quantity, and different preceding displacements:

| Preparation | Preceding displacement $u$ | Predicted outgoing displacement $-u-v$ |
|---|---|---|
| A | $(-1,1,0)$ | $(1,0,-1)$ |
| B | $(1,1,0)$ | $(-1,0,-1)$ |

Both preparations satisfy the equilateral turn condition. A response determined solely by $v$ must give the same outgoing distribution in both trials. The proposed two-link update sends the two pulses in different directions. Recording the outgoing link at this single site distinguishes the predictions before either circuit is complete.

## 5. What this construction establishes

The ternary shell admits an exactly recurring oriented state under a specified rule with two-link memory. The geometry fixes the closing displacement once closure is required. It leaves open why an arriving pulse would select closure, how the required history is carried or stored, and under what conditions a freely propagating pulse enters this state. The equal-channel postulate for an outward launch does not determine those transitions.

The period counts completed transfers. Along this orbit every transfer advances the pulse, so the count of three alone does not establish the separate interpretation of `001` as two accumulation stages followed by a release. Likewise, exact recurrence on the specified domain establishes neither stability under perturbation nor an inertial mass. Each requires its own observable and evolution law.
