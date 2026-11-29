# Recovering a snapshot after the observer's phase changes

## Measurement protocol

At source tick $t$, the 26 shell sites record their phases $p_i$.
The center phase at that tick is $c$. The target is the labeled
snapshot $r_i=p_i-c$. All arithmetic is modulo three.

Each direct channel delivers its recorded trit with its site identity
preserved. The center completes the readout at a later tick, when its
own phase is $n$. Source sampling, retention, and delivery are explicit
conditions of this protocol. Their physical implementation remains
a question for the update law.

## One trit corrects the entire snapshot

Using its current phase, the center initially obtains $u_i=p_i-n$.
Define its phase change as $\delta=n-c$. Then, for every shell site,

$$
r_i=u_i+\delta.
$$

The center can retain either its source phase or the accumulated
phase change. One trit suffices for all 26 channels, regardless of
how many ticks delivery takes.

One trit is also necessary in the worst case if the only available
data are the delivered shell values and the current center phase.
Hold these data fixed. Each of the three possible source phases
produces a different target snapshot. Distinguishing the three
possibilities requires three distinguishable memory states.

Even without that memory, the center retains an exact observable:
$u_j-u_i=p_j-p_i$. A change of reference preserves every difference
between shell sites. The missing information concerns the relation
of the shell to the center at the source tick.

## Recovery from one central line

Suppose the center has forgotten $c$, but an independently stored
source-tick balance is available for one axis through the center.
Let $p$ and $q$ be its endpoint phases and let $L=c+p+q$ be the
stored balance. At reception the two relative readings are
$u=p-n$ and $v=q-n$. Their discrepancy with the stored balance is

$$
u+v-L=-2n-c=n-c=\delta \pmod 3.
$$

Thus any one of the 13 central lines recovers the missing trit.
With several independently stored lines, all should give the same
correction. Disagreement rules out a single reference shift as
a complete explanation of the readings. Agreement alone cannot
establish that every shell sample came from the intended tick.

The stored balance carries source information of its own. Computing
it from the same two received readings supplies no independent check.

## Why a line away from the center cannot help

On a line containing three shell sites, the sum at reception is

$$
(p_i-n)+(p_j-n)+(p_k-n)=p_i+p_j+p_k.
$$

All three reference terms cancel. Even the complete collection of
such line sums carries no information about the forgotten center
phase. This is a symmetry of the measurement; it makes no claim
about conservation of energy or the microscopic evolution.

## Exhaustive checks and a counterexample

| Check | Result |
|---|---:|
| Assignments of $c,n,p,q$ tested on a central line | 81 |
| Cases yielding each correction $-1,0,+1$ | 27 each |
| Incorrect recovered corrections | 0 |
| Assignments tested with a third shell endpoint | 243 |
| Noncentral line sums altered by the reference shift | 0 |

The algebra applies to arbitrary shell snapshots. Each endpoint
uses the same correction, so the central-line check only needs
the four trits on which the correction depends.

**Counterexample to recovery from mixed sampling ticks.** Keep the
center at zero. In trial A, one shell site is zero at both ticks.
In trial B, it is $+1$ at the source tick and zero at the next tick.
All other sites agree. If this channel samples only at the next tick,
the delivered records and center memory are identical in both trials.
Their intended source snapshots differ. This counterexample applies
when the update law places no further restriction on the two histories.

Late delivery of a retained source sample permits exact recovery.
Late sampling can erase the value that recovery requires.

## Experimental comparison and next question

Synchrophasor measurements use a specified time reference to make
phase readings comparable. NIST describes UTC as the common reference.
The observable in that setting is an electrical phase angle. This
cell uses discrete phase differences and has no external UTC input.
The shared operational requirement is to identify the source event
to which a reading belongs. [NIST Technical Note 2189](https://doi.org/10.6028/NIST.TN.2189)

The next dynamical test is whether a center and its shell can
identify a common sampling event using only their existing local
state and update rule. A repeating three-phase label alone leaves
ticks $t$ and $t+3$ indistinguishable. A successful protocol must
show how the receiver distinguishes a retained reading from an
earlier cycle, or prove a delivery bound that excludes that case.
```
