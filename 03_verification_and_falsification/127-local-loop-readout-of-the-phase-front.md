# 127. Reading a signed phase arrival from local loops

[Widening first-arrival front](./126-widening-first-arrival-front.md) ·
[Loop consistency identity](./121-minimal-phase-winding-on-an-active-background.md)

## Local readout at the causal boundary

Use the active background $b_{x,y,z}(t)=t+x-y$ modulo three.
The origin receives the single shift $s=+1$ or $s=-1$ at time zero.
Choose a branch sign $d\in\{-1,+1\}$, an integer $n\ge1$, and
$-n\le z\le n$. Use the following four sites:

$$
\begin{aligned}
P&=(dn,dn,z),\\
X&=P+(d,0,0),\\
Y&=P+(0,d,0),\\
C&=P+(d,d,0).
\end{aligned}
$$

All six links exist in the 26-neighbor graph. Only their adjacency
and the specified traversal order enter the readout. In particular,
the four sites need not enclose a spatial volume.

At update $n$, the front theorem gives a shift $s$ at $P$.
Each of $X,Y,C$ has at least one index of magnitude $n+1$.
None can yet have received a disturbance from the origin.
Relative to the common background phase at $P$, their phases
are $d,-d,0$, respectively. These three undisturbed neighbors
therefore supply all three phase references locally.

## What the loops report

For an oriented triangle use the balanced winding

$$
W(A,B,C)=
\frac{B(\phi_B-\phi_A)+B(\phi_C-\phi_B)+B(\phi_A-\phi_C)}{3},
$$

where $B$ takes the balanced residue modulo three.
A triangle with a repeated phase has winding zero. A circuit
through all three phases has winding $+1$ or $-1$.

| State at P | $W(P,X,Y)$ | $W(P,Y,C)$ | $W(P,C,X)$ | $W(X,Y,C)$ |
|---|---:|---:|---:|---:|
| Undisturbed | $d$ | 0 | 0 | $d$ |
| First arrival with $s=d$ | 0 | $d$ | 0 | $d$ |
| First arrival with $s=-d$ | 0 | 0 | $d$ | $d$ |

For example, when $s=d$, the phase at $P$ agrees with $X$.
Both triangles containing the link $PX$ then have a repeated
phase. The remaining triangle $PYC$ has all three phases.
The case $s=-d$ exchanges the roles of $X$ and $Y$.

At every earlier update all four sites are undisturbed by locality.
A common advance of the background leaves each winding unchanged.
Thus the table identifies the first arrival and its sign on this
preparation using labeled loop readings alone.

## What a pooled detector loses

For any phases at these four sites, cancellation of oppositely
traversed links gives

$$
W(P,X,Y)+W(P,Y,C)+W(P,C,X)=W(X,Y,C).
$$

Throughout this first-arrival test the reference loop stays fixed.
Exactly one loop through $P$ carries its winding. Summing the
three readings, or simply counting nonzero loops, discards the
arrival information. Retaining the identity of the active loop
separates the undisturbed state and both arrival signs.

## Verification and scope

A periodic 33-by-33-by-33 simulation used the actual synchronous
two-layer update. At each of the first 15 updates, both branches
and every $z$ from $-n$ through $n$ were checked for both initial
shift signs. All 1,020 local checks matched the predicted
pre-arrival and arrival records.

The result establishes an observable on a specified active
background. It assumes distinguishable local links and a common
snapshot of the four sites. A physical acquisition mechanism,
an asynchronous read protocol and detector back-reaction remain
open.
