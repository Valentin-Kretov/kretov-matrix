# Capture into a Triangular Cycle and Recovery of the Predecessor

[Two-link memory and triangle closure](./TWO_LINK_MEMORY_AND_TRIANGLE_CLOSURE.md) · [Retention on an oriented triangle](./TRIANGLE_CIRCULATION_GAIN.md) · [Path lengths and return](./PATH_LENGTHS_AND_RECURRENCE.md)

The proposed two-link rule sustains an excitation already prepared on a triangular orbit. The manuscript also proposes that interacting pulses can form a circulating excitation. These claims pose different mathematical problems. Sustained circulation specifies the update on the orbit. Formation requires an update for states outside it.

## 1. The predecessor on the triangle

Write the local state as $(x;u,v)$, where $x$ is the current site and $u,v$ are the two most recent displacements in traversal order. On the equilateral domain, the closing displacement is $w=-u-v$ and the update is

$$
U(x;u,v)=(x+w;v,w).
$$

The current state determines its predecessor. Its previous position was $x-v$. Its previous memory pair ended in $u$, and its earlier displacement had to close the same triple. Hence

$$
U^{-1}(x;u,v)=(x-v;-u-v,u).
$$

A direct substitution checks the formula: the closing displacement computed from $(-u-v,u)$ is $v$, so the next position is $x$ and the next memory pair is $(u,v)$. Every state of this orbit therefore already has a predecessor on the orbit.

## 2. Exact finite-time capture requires two predecessors

Let $F$ be a deterministic update on **complete** states and let $C$ be a periodic orbit of $F$. Suppose an initial state outside $C$ enters it after finitely many updates. At the first entry, write the transition as

$$
F(s_{\mathrm{in}})=s_*,
\qquad s_{\mathrm{in}}\notin C,\qquad s_*\in C.
$$

Since $C$ is periodic, there is a state $s_{\mathrm{cyc}}\in C$ immediately preceding $s_*$ on the cycle. Thus

$$
F(s_{\mathrm{cyc}})=F(s_{\mathrm{in}})=s_*,
\qquad s_{\mathrm{cyc}}\ne s_{\mathrm{in}}.
$$

The entry transition is therefore many-to-one. In particular, an injective update, for which distinct complete states have distinct successors, cannot capture an external state into an exact periodic orbit in finite time. The proof uses neither a finite lattice nor a choice of numerical base. It applies directly to states built from ternary coordinates and directional memory.

The result concerns exact equality at a finite update. Asymptotic approach, long residence near a cycle, and recurrence within measurement resolution are separate possibilities.

## 3. A local vortex can recur while the environment changes

For a collision calculation, write the complete state as $s=(h,e)$. Here $h$ contains the variables assigned to the candidate vortex, and $e$ contains the remaining degrees of freedom, including any outgoing excitation.

Two different collision histories can produce the same local vortex state $h_*$ under an injective full update if their complete successors remain distinguishable. Those successors then have the form

$$
(h_*,e_1),\qquad (h_*,e_2),\qquad e_1\ne e_2.
$$

Likewise, observing $h_{n+3}=h_n$ establishes a three-update return of the recorded local state. Establishing a period of the complete state also requires $e_{n+3}=e_n$. Establishing sustained local circulation requires the local return to persist through subsequent circuits under the actual coupling to the environment.

This argument identifies where information about formation could reside. Whether the Kretov lattice transports it away, retains it nearby, or merges histories in its full update remains a question for the collision law.

## 4. A decisive check for a proposed formation law

Prepare two incoming pulses outside the triangular orbit and specify their directions, quantities, local memories, and initial environment. At the first claimed capture, record three items:

| Record | Question it resolves |
|---|---|
| Complete predecessor and successor of the collision | Which update actually places the excitation on the proposed orbit? |
| Successor obtained from the on-orbit predecessor under the same full law | Do the collision and the ordinary circuit step produce the same complete state? |
| Local and environmental states on subsequent circuits | Does recurrence hold for the tracked path, the full vortex, or the entire lattice? |

An exact coincidence of the two complete successors provides an explicit witness of non-injectivity. Agreement confined to the vortex variables instead directs the calculation to the environmental record. The current triangle rule specifies the circuit step; a formation claim requires the collision step as well.
