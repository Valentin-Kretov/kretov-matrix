# 130. Exact block memory and locked phase pairs

[Boundary phases and one-step response](./129-boundary-phases-and-block-response.md)

## What must an upper-level state preserve?

Consider the exact layered reduction of the 26-neighbor model.
A block has three previous phases and three current phases, giving
729 microscopic memory states. At each update the two incident
phases are supplied in left–right order. Two states are equivalent
for a specified readout if they produce identical output histories
for every common sequence of these inputs.

Write the current layers as $(a,b,c)$ and define

$$
F(a,b,c)=
\begin{cases}
a,&a=c,\\
b,&a\ne c.
\end{cases}
$$

This is both the block phase and the layered microscopic selector.
For incident phases $(l,r)$ the three local selections are
$F(l,a,b)$, $F(a,b,c)$ and $F(b,c,r)$. To each selection add its
layer's current phase and subtract its previous phase modulo three.
Shift the two memory layers forward after updating all three sites.

## A pair that retains its rhythm under every input

Suppose the left and middle layers share both their previous phase
$p$ and their current phase $b$. Their two selectors then equal
$b$ for every incident phase and every right-layer state. Both
advance to $2b-p$ modulo three. Induction preserves equality
of the two stored phases at these sites. The middle and right
layers obey the same argument.

The block readout equals the synchronized pair's phase at every
update. Its phase increment $b-p$ stays constant. This includes
a stationary rhythm and the two directions of cyclic advance.

For a fixed ordered pair $(p,b)$, locking the left and middle
layers leaves nine possible memories for the right layer.
Locking the middle and right layers gives nine more, with the
fully synchronized block counted twice. The union has 17 states.
There are nine choices of $(p,b)$. Different choices give
different present or next block phases.

## Exhaustive classification

For each of the 729 states tabulate its successor under each
of the nine inputs. Initially assign the same label to states
with the same current output. To refine a label, append the ordered
list of the nine successor labels and group identical records.

After $h$ refinements the labels distinguish output histories
through $h$ updates for every input word of that length. Once
a refinement makes no further split, the partition is stable
for every longer word.

| Retained output | Initial classes | After one update | After two | Stable classes |
|---|---:|---:|---:|---:|
| Block phase | 3 | 261 | 585 | 585 |
| Left phase, block phase, right phase | 21 | 711 | 729 | 729 |

For the block-phase output, the stable partition has nine classes
of size 17 and 576 singletons. The locked-pair construction
accounts for every nonsingleton class:

$$
9\cdot17+576=729.
$$

Among the 27 preparations with previous phases equal to current
phases minus one, the block-phase class counts are 3, 9 and 15
at horizons zero, one and two. The nine one-step response classes
of step 129 therefore retain distinct future behaviors that first
become visible on the second update.

## Scope of the closure result

A locked pair gives an exact autonomous block-phase rhythm even
while the third layer responds to its surroundings. That layer
can still carry distinct information to a neighboring block.
If exact labeled boundary phases must also be reproduced under
arbitrary incident inputs, every microscopic memory state is
distinguishable within two updates.

This calculation concerns layered blocks under supplied boundary
histories. Extending the conclusion to a closed network requires
checking which distinguishing input histories its neighbors can
generate. General three-dimensional preparations require their
own closure test.
