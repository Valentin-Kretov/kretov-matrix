# Closed Shell Paths and the Condition for Persistent Circulation

[Axioms and postulates](../AXIOMS_AND_POSTULATES.md) · [Path lengths and return](./PATH_LENGTHS_AND_RECURRENCE.md) · [Verification protocols](../../03_verification_and_falsification/VERIFICATION_PROTOCOLS.md)

The manuscript proposes that an impulse can turn at a site and enter a circulating state. Two questions can already be posed precisely. Does the ternary lattice admit a closed route entirely on one shell? What must a local evolution rule reproduce for an excitation to persist on that route?

## 1. A three-link route on one shell

Place the center at $o=(0,0,0)$ and choose three face-center sites:

$$
A=(1,0,0),\qquad B=(0,1,0),\qquad C=(0,0,1).
$$

Each site belongs to the shell of $o$. By the translated-cell axiom, each can also serve as the center of its own neighborhood. Consequently, a transition from one site to another is geometrically available whenever their displacement is a nonzero triple in $\{-1,0,+1\}^3$.

| Transition | Displacement | Length in axial steps |
|---|---|---:|
| $A\to B$ | $(-1,+1,0)$ | $\sqrt{2}$ |
| $B\to C$ | $(0,-1,+1)$ | $\sqrt{2}$ |
| $C\to A$ | $(+1,0,-1)$ | $\sqrt{2}$ |

The three displacements sum to zero. No transition retraces the preceding link. The vertices and straight segments lie in the plane $x+y+z=1$, which excludes the center $o$. Thus the route closes on three distinct shell sites without crossing the center or switching path-length classes.

A **face center** here identifies the position of a site relative to $o$. An **edge-class transition** identifies its displacement relative to the previous site. Keeping those reference points explicit explains how three face centers can be joined by three links of length $\sqrt{2}$.

## 2. Closure does not select an orientation

The same neighborhood relation admits both $A\to B\to C\to A$ and $A\to C\to B\to A$. They visit the same sites, have the same total length $3\sqrt{2}$, and return to the same starting position. A record of occupied sites at the beginning and end cannot distinguish them. A time-ordered record of directed transfers can.

This distinction matters for a proposed vortex. Equal transfers in both directions can produce repeated visits to all three sites while the net circulation is zero.

## 3. A directional observable for the simulation

Choose $A\to B\to C\to A$ as the positive orientation. Let $Q_{AB}$ denote the quantity transferred from $A$ to $B$ over one observation interval, and use the same convention for the other five directed links. Define

$$
J_{\triangle}
=(Q_{AB}-Q_{BA})+(Q_{BC}-Q_{CB})+(Q_{CA}-Q_{AC}).
$$

This is an observable constructed from a transfer record. Its definition introduces no coupling or adjustable weight. A pulse of quantity $q$ completing one positive circuit contributes $3q$, since it crosses three links. A reverse circuit contributes $-3q$. Equal completed circuits in opposite directions give zero.

A nonzero value alone cannot establish a completed circuit: one isolated transfer from $A$ to $B$ already contributes to the sum. To test the proposed mechanism, retain the three link differences separately, preserve their time order, and record any transfer between the triangle and the surrounding shell.

## 4. What a persistent circulating solution must reproduce

For the simplest candidate, initialize a pulse arriving at $A$ from $C$. Its state at $A$ includes the incoming direction and any local variables used by the evolution rule. Apply the same rule at each site. A periodic circulating solution on this triangle must satisfy three conditions:

1. **Routing.** The update produces the ordered transfers $A\to B$, $B\to C$, and $C\to A$ without an instruction that explicitly prescribes this triangle.
2. **State return.** On arrival back at $A$, the excitation recovers its initial incoming direction, transferred quantity, and all internal variables needed for the next circuit. Any changes left in the surrounding cells must be included if they can affect that circuit.
3. **Persistence.** Further applications of the rule reproduce the circulation. Stability under perturbation is a separate, stronger claim and requires a specified perturbation and a measure of the response.

The equal-channel postulate already constrains the proposed mechanism. If a newly arrived pulse at each site undergoes the same equal outward division and no other interaction occurs, only $1/26$ of that incoming portion follows the next specified link. After three divisions, the contribution following that particular ordered route is $q/26^3$. Other routes may also return quantity to $A$; the total at $A$ does not identify which route it followed.

The exact result is a closed, oriented path permitted by the original ternary geometry. The remaining physical question is concrete: what state-dependent interaction can sustain directed circulation under the same local law that also permits outward propagation? Relating such a solution to mass would then require a derived inertial observable.
