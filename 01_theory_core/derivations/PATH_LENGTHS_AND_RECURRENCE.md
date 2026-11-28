# Path Lengths, Delays, and Return in the Ternary Cell

[Axioms and postulates](../AXIOMS_AND_POSTULATES.md) · [Lexicon](../../02_ontology_and_lexicon/LEXICON_TABLE.md) · [Shell transfer symmetry](./SHELL_TRANSFER_SYMMETRY.md)

The manuscript connects the three shell distances with delayed arrival and the proposed direction of time. Three questions arise. When do signals reach the shell? Can a signal return to its starting site? Can the previous state of the entire lattice be recovered? Each question requires a different observable.

## 1. What the cell fixes

Let $\ell$ denote one axial lattice step. For a shell offset $v=(x,y,z)$ with coordinates in $\{-1,0,+1\}$, the straight path from the center to the destination has length

$$
L(v)=\ell\sqrt{x^2+y^2+z^2}.
$$

| Destination | Channels | Path length |
|---|---:|---:|
| Face center | 6 | $\ell$ |
| Edge midpoint | 12 | $\sqrt{2}\,\ell$ |
| Vertex | 8 | $\sqrt{3}\,\ell$ |

The geometry fixes these lengths. The equal-channel postulate fixes the share sent to each destination. Neither premise specifies when the share arrives.

## 2. Conditional result for a common propagation speed

Suppose a pulse travels each straight path at the same constant speed $c>0$, with simultaneous launch and no waiting at the source. This is an explicit transport hypothesis. No numerical value for $c$ is needed. Writing $\tau=\ell/c$, the three one-way travel times are

$$
t_F=\tau,\qquad t_E=\sqrt{2}\,\tau,\qquad t_V=\sqrt{3}\,\tau.
$$

Thus the six face-center destinations are reached together, followed by the twelve edge midpoints and then the eight vertices. If the pulse divides equally among all 26 channels, the corresponding fractions arriving in these three groups are $3/13$, $6/13$, and $4/13$.

This yields a conditional observation with no fitted time scale: relative to the first arrival, the other two arrival times must have ratios $\sqrt{2}$ and $\sqrt{3}$. The ratios test the common-speed, straight-path hypothesis for that transfer. A model in which every neighbor receives its share after one lattice update would have a different timing law on the same cell.

## 3. What incommensurate delays establish

Consider repeated uninterrupted traversals of paths from a single radial class. Suppose each traversal takes exactly that class's one-way travel time. An exact coincidence after $m$ face-class traversals and $n$ edge-class traversals would require

$$
m\tau=n\sqrt{2}\,\tau,
\qquad m,n\in\{1,2,3,\ldots\}.
$$

This would give $m/n=\sqrt{2}$, which is impossible because $m/n$ is rational. The same argument applies to the other two class pairs: their time ratios involve $\sqrt{3}$ or $\sqrt{3/2}$, both irrational.

Consequently, two such sequences started together have no later **exact coincidence of traversal completions** across different classes. The statement concerns fixed-class sequences with no pauses or interactions. Finite timing resolution also matters: two arrivals can fall within the same measurement window without being mathematically simultaneous.

## 4. A return path inside the same cell

Choose any shell site $v$. If the local transport rule permits transmission back along the same connection, the route

$$
o\longrightarrow v\longrightarrow o
$$

returns to the center after $2L(v)/c$. For a vertex, the return time is $2\sqrt{3}\,\tau$. The return requires no synchronization with the face or edge channels.

This example establishes that the shell geometry permits a closed route. Whether the cell actually sends a pulse along it depends on what happens at $v$. Returning to the same site also leaves open whether the pulse amplitude, its direction, and the states of the other sites have returned to their initial values.

## 5. The open condition for an arrow of time

Let $s$ denote a physically admissible state containing every variable the model assigns to sites and channels. Once a deterministic update $U$ is specified, two distinct tests become possible:

- **Exact state recurrence.** For a given initial state $s$, does some positive number of updates $n$ satisfy $U^n(s)=s$?
- **Recovery of the predecessor.** Can two distinct admissible states $s_1$ and $s_2$ produce the same complete successor, $U(s_1)=U(s_2)$? An explicit pair would prove that the predecessor cannot always be uniquely reconstructed from the successor.

The tests are logically independent. For example, a pulse advancing by one axial site per update on an infinite lattice never revisits its starting site. Yet its previous position is recovered exactly by subtracting one axial step. Absence of recurrence alone therefore cannot establish loss of information about the past.

For the Kretov Matrix, the decisive missing specification is the update at a site reached by one or more pulses: which incoming quantities are retained, which are combined, and which are transmitted to neighboring cells. That rule would allow the proposed direction of time to be tested at the level of a complete state. The three geometric path lengths already supply an exact test of the narrower timing hypothesis in Section 2.
