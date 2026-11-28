# Retention on an Oriented Triangular Route

[Closed shell paths](./CLOSED_PATHS_AND_CIRCULATION.md) · [Directional memory test](../../03_verification_and_falsification/DIRECTIONAL_MEMORY_TEST.md) · [Three-transfer returns](./RETURN_AFTER_TWO_AND_THREE_TRANSFERS.md)

A pulse returning to a site can arrive from several directions. To test circulation on a particular triangle, record both its position and its incoming displacement. One circuit is complete when the pulse recovers this directed state after traversing the specified three links.

## 1. Identify the three turns

Use the shell sites $A=(1,0,0)$, $B=(0,1,0)$, and $C=(0,0,1)$. Denote the successive displacements on the oriented route by

$$
u=B-A=(-1,1,0),\qquad
v=C-B=(0,-1,1),\qquad
w=A-C=(1,0,-1).
$$

All three belong to the edge class and satisfy $u+v+w=0$. Start the record when a pulse reaches $A$ from $C$. Its incoming displacement is $w$. The required turns are then $w\to u$ at $A$, $u\to v$ at $B$, and $v\to w$ at $C$. On reaching $A$ again, the incoming displacement is again $w$.

## 2. Measure the portion that follows the whole circuit

Let $K_A(u\mid w)$ be the fraction sent along $u$ at $A$ from the portion that arrived along $w$. Define the corresponding fractions at $B$ and $C$ in the same way. For a path-resolved record, the fraction retained through one complete circuit is

$$
G_+
=K_A(u\mid w)\,K_B(v\mid u)\,K_C(w\mid v).
$$

This multiplication follows by taking the retained fraction of the preceding portion at each turn. The factors must describe the conditions actually encountered along the route. Reusing values from isolated pulse trials requires evidence that the changed pulse quantity, the local state, and any simultaneous arrivals leave those fractions unchanged.

| Local response along the route | Fraction at each required turn | Fraction completing one circuit |
|---|---:|---:|
| Equal division among all shell directions | $1/26$ | $(1/26)^3$ |
| Equal division within the incoming radial class | $1/12$ | $(1/12)^3$ |

The second row uses the control case from the directional memory test. Since all three links have the same radial class, retaining that class increases the fraction that follows the triangle. Eleven other edge-class directions remain available at each turn.

## 3. Exact condition for lossless repetition

Assume nonnegative conservative transfer, no replenishment of the tracked portion, and the same three turn fractions on each circuit. If the initial tracked quantity is $Q_0>0$, the amount that has followed this particular route on every circuit through circuit $n$ is

$$
Q_n=Q_0G_+^n.
$$

Each turn fraction lies in $[0,1]$. Their product equals one precisely when all three equal one:

$$
G_+=1
\quad\Longleftrightarrow\quad
K_A(u\mid w)=K_B(v\mid u)=K_C(w\mid v)=1.
$$

If even one fraction is strictly below one, the continuously tracked portion decreases on each repetition for $0<G_+<1$, or vanishes on the first circuit for $G_+=0$. Material arriving later by another route can increase the total measured at $A$. A detector that records only that total cannot establish uninterrupted circulation on this triangle.

## 4. Orientation and the physical interpretation

For the reverse circuit $A\to C\to B\to A$, begin at $A$ with incoming displacement $-u$. Its retention fraction is

$$
G_-
=K_A(-w\mid -u)\,K_C(-v\mid -w)\,K_B(-u\mid -v).
$$

Comparing $G_+$ and $G_-$ under matched preparations tests whether the local response favors one orientation. Equal retention in both orientations is compatible with a pulse circulating in either direction as selected by its initial state. A preference for one orientation and persistence in a chosen orientation are distinct observables.

For the manuscript's vortex hypothesis, the open task is to derive the turn fractions from a local state and update law. Assigning unit fractions to three selected turns by hand would prescribe the desired orbit. A derivation must show how the same local law produces the orbit from its initial conditions and how it responds to perturbations. If the proposed excitation occupies several paths, the corresponding test is recurrence and stability of that full distribution.
