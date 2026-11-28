# Vector Balance in a Paired Triangle Circuit

[Paired circulation seed](./PAIRED_CIRCULATION_SEED.md) · [Collision geometry](./OBLIQUE_COLLISION_TRIANGLE.md) · [Executable two-circuit check](../../04_computational_and_it_sdk/examples/verify_paired_circulation.py)

The paired-circulation rule preserves the quantity carried by each pulse. It also changes the directions of both pulses at the collision site. The size, direction, and location of these changes can be calculated before assigning any physical momentum to a lattice step.

## 1. A directional observable fixed by the route

Let two equal pulses arrive at $x$ with edge-class displacements $u$ and $v$, where

$$
|u|^2=|v|^2=2,\qquad u\cdot v=1.
$$

At each transfer, record the sum $S$ of the two directed steps, in axial step units. Immediately before the collision $S_{\rm in}=u+v$. Cross-routing sends the first pulse along $-v$ and the second along $-u$. Hence

$$
S_{\rm out}=-(u+v),\qquad
\Delta S_x=-2(u+v).
$$

Since $|u+v|^2=2+2+2=6$, the change has magnitude $2\sqrt{6}$ for every admissible pair. Its direction is opposite to the bisector of the incoming displacements. For $u=(1,1,0)$ and $v=(1,0,1)$ the change is from $(2,1,1)$ to $(-2,-1,-1)$.

## 2. Where the balance is restored over one circuit

Write $A=x-u$ and $B=x-v$. Track arrivals and departures through three successive updates, beginning with the collision at $x$. A change at $A$ or $B$ is the outgoing step there minus the incoming step of the pulse visiting that site.

| Update | Change at $x$ | Change at $A$ | Change at $B$ | Sum over sites |
|---|---|---|---|---|
| Collision at $x$ | $-2(u+v)$ | $0$ | $0$ | $-2(u+v)$ |
| First turns at $A,B$ | $0$ | $2u-v$ | $2v-u$ | $u+v$ |
| Second turns at $A,B$ | $0$ | $2u-v$ | $2v-u$ | $u+v$ |
| **Full circuit** | **$-2(u+v)$** | **$4u-2v$** | **$4v-2u$** | **$0$** |

For example, at the first turn at $A$, the pulse arrives along $-u$ and leaves along $u-v$. Its change is $(u-v)-(-u)=2u-v$. On the next update the other pulse visits $A$, arrives along $v-u$, and leaves along $u$. Its change is again $2u-v$.

The sum vanishes over the circuit because the pair recovers both incoming directions. The three site totals are individually nonzero. A simulation checking only the full-period sum would miss this spatial distribution.

## 3. Conditional physical interpretation

Suppose a later version of the theory assigns each of these equal pulses a momentum of common magnitude $p$, parallel to its current link. All links here have length $\sqrt{2}$ in axial units, so a pulse on step $d$ would carry momentum $p\,d/\sqrt{2}$. Under that identification, every entry in the table converts to a change in pulse momentum by multiplication by $p/\sqrt{2}$.

Local momentum conservation would then require the lattice or another specified carrier to receive the opposite change at each event. At the collision site the required recoil would be

$$
\Delta P_{\rm lattice}(x)
=\frac{2p}{\sqrt{2}}(u+v),
\qquad
|\Delta P_{\rm lattice}(x)|=2\sqrt{3}\,p.
$$

Here $p$ denotes the putative momentum of a prepared pulse. The routing rule supplies no value for it. The result specifies the ratio of the required recoil to that momentum.

If each site simply stored its recoil, its stored vector would change by the same nonzero amount on every circuit. In that extension, recurrence of the pulse paths would coexist with a changing lattice state. A claim of recurrence of the complete state would require an explicit mechanism that transports or returns these site contributions.

## 4. What the measurement distinguishes

For equal incoming pulses, cross-routing and ordinary retracing produce the same two outgoing directions at $x$. Both therefore predict the same immediate change in $S$. To distinguish the rules, identify which incoming pulse leaves along each outgoing link or follow the paths through the next turn.

The existing simulation establishes exact recurrence of the recorded pulse states. A momentum claim requires an additional observable: the vector carried on a link and the equal-and-opposite exchange at a turn. The table specifies the local balance that such a definition must satisfy for this circuit.
