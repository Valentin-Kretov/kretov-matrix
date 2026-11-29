# 134. Every visible two-snapshot history admits every next snapshot

[Layered block response](./129-boundary-phases-and-block-response.md) ·
[Block memory under repeated updates](./130-exact-block-memory-and-locked-phase-pairs.md)

## Question

Fix the microscopic law, the aligned block partition and the
readout. If an observer knows the previous and current phases
of all three blocks in a periodic nine-layer network, which next
three-trit snapshots can that observer exclude?

Allow every complete microscopic memory state. This choice tests
the unrestricted claim. A physically specified preparation could
restrict the result.

## Network and update

Every site in one layer has the same phase. Its 26 neighbors
contribute phase counts with weights 9, 8 and 9 from the left,
own and right layers. The selector chooses the most frequent
phase and returns the site's own phase on a tie. For three layer
phases this reduces exactly to

$$
F(a,b,c)=
\begin{cases}
a,&a=c,\\
b,&a\ne c.
\end{cases}
$$

Let x be the current nine-trit word and p the previous one.
With periodic indices the next microscopic word is

$$
y_i=F(x_{i-1},x_i,x_{i+1})+x_i-p_i\pmod 3.
$$

The aligned block map C applies F to each consecutive triple.
Within a block each layer has nine sites. Thus this is precisely
the 27-site plurality rule with central-site tie resolution.

## Exhaustive protocol

1. Enumerate all 19,683 current words x and all 19,683 previous
   words p independently.
2. Compute y and group each output C(y) by the key (C(p), C(x)).
3. For each key, count the distinct next three-trit words.
4. As a separate comparison, apply the same layered update law
   directly to the three-site ring with inputs C(p) and C(x).
   Compare its prediction with C(y).

| Quantity | Exact result |
|---|---:|
| Complete microscopic preparations | 387,420,489 |
| Distinct two-snapshot coarse keys | 729 |
| Keys admitting all 27 next coarse words | 729 |
| Direct coarse-law matches, all three outputs | 39,146,733 |
| Direct coarse-law matches, one fixed output | 185,472,909 |

Hence no deterministic function of the two visible snapshots
alone predicts the next snapshot for every allowed preparation.
Indeed, those snapshots exclude none of the 27 possibilities.
This is a one-update statement; it does not establish that
arbitrary longer output sequences are realizable.

## Independent arithmetic check

Fix the full current word and a previous coarse word. These
determine the direct coarse prediction. For each of the three
blocks separately, enumerate the previous fine triples consistent
with its previous coarse trit. Count those that yield the desired
output in that block. Conditional on the full current word,
the three choices of previous block memories are independent.
Multiply the three counts and sum over all fixed inputs.
This second calculation gives 39,146,733 full matches.

## Hand-checkable witness

Repeat each indicated microscopic triple three times around
the ring. Preparation A uses previous and current triples 000
and 000. Its next triple is 000. Preparation B uses 020 and 001.
Its current selector is 000 and its next triple is 011.
Both previous and current coarse words are 000 in both runs.
Their next coarse words are 000 and 111 respectively.

## Interpretation

All coarse snapshots are consistent with their complete fine
histories. Consistency does not make the coarse observation
sufficient for prediction. Selecting a hidden preparation after
observing the outcome can reproduce any next snapshot in this
test. An empirical use requires independent restrictions on
the preparation, additional observables, or a predictive law
for the hidden states.

The enumeration concerns one exact sector of the phase network.
It assigns no physical event probabilities and introduces no
coupling between a conscious choice and the phase update.
