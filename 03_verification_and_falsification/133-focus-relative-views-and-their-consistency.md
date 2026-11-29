# 133. Different focus-relative views of one phase configuration

## What zero means for a focus

Let each node carry a cyclic ternary phase. For a focus at i,
the reading of node j is

$$
r_i(j)=B(\phi_j-\phi_i),
$$

where B returns the balanced residue in {-1,0,+1}.
Then $r_i(i)=0$ for every phase of the focus. The notation
0–26 denotes a relative origin with 26 immediate links.
The arithmetic quotient 0/26 is zero.

## Exact change-of-focus rule

Where the nodes in question are available to both readings,

$$
r_k(j)=B\bigl(r_i(j)-r_i(k)\bigr).
$$

This follows by subtracting the two phase differences. It gives
a consistency test on overlapping views without an absolute
clock phase. In particular, opposite readings of a shared link
sum to zero. Around any closed walk their sum is zero modulo
three; the integer sum can retain nonzero winding.

Test all 81 phase assignments on four mutually adjacent nodes.
For each assignment choose each of the four nodes as focus and
reconstruct all 16 ordered pair differences from its record.
All 5,184 reconstructions agree with direct phase subtraction.

## How many local pictures can the same cell admit?

For a fixed focus, its 26 labeled link readings form a word
of 26 trits. Every word can be realized on a single snapshot:
choose the focus phase, then set each neighboring phase from
its prescribed relative reading. Each word has exactly three
absolute-phase realizations on these 27 nodes, related by a
common phase shift. There are therefore exactly $3^{26}$
relative words before restrictions from a specified preparation,
history or additional observations.

Records on overlapping cells must agree on their shared phase
relations. Giving every center 26 local channels does not make
its record independent of the records of its neighbors.

## Focus choice, scale and action

Re-anchoring a view preserves pair differences on the common
nodes. Recursive block readout can discard them: distinct fine
states can have the same coarse record. A focus trajectory can
sample a changing phase front, but choosing a trajectory for a
readout does not supply a feedback law. For a choice to affect
future node phases, a physical interaction must enter the update.

A fixed ambiguous visual stimulus provides a useful external
comparison. A model of spontaneous perceptual switching would
have to generate a change in the observer's internal readout
while the input remains fixed. Manually changing the reference
demonstrates two available views but supplies no switching time
or mechanism.

[Experimental comparison: voluntary control of reversible-figure perception](https://pubmed.ncbi.nlm.nih.gov/35833335/)
