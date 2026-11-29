# 128. A ternary block phase and its dynamical closure test

[Microscopic two-layer rule](./123-reversible-phase-memory-and-local-recurrence.md)

## A candidate readout for 27 active sites

Choose an aligned partition into 3-by-3-by-3 blocks. For each
block count the occurrences of the three cyclic phases. If there
is a unique most frequent phase, return it. Otherwise return the
phase of the central site, following the microscopic tie convention.
Denote this map by C. A phase labeled 2 is the residue of −1.

The map is defined on every block configuration. It preserves a
uniform phase, commutes with a common cyclic phase shift, and is
invariant under rotations of the block about its center.
The partition and readout are explicit modeling choices.

## Test for an autonomous upper-level rule

Let the microscopic state consist of the previous and current
phase layers. Apply C separately to both layers of every block.
For any deterministic prediction from this coarse record to exist,
all microscopic preparations with the same record must produce
the same future coarse layer at the chosen prediction time.

A single pair with identical inputs and different outputs rules
out every deterministic predictor using only that record,
regardless of the size of its coarse neighborhood.

## Exact layered counterexample

Use a phase pattern constant within each layer and periodic
after nine layers. Group consecutive layers in threes. A site
reads 9 neighbors in the preceding layer, 8 in its own and 9
in the following layer. This is an exact restriction of the
26-neighbor update. A block contains 9 sites from each of its
three layers.

For each preparation choose the previous microscopic phase at
every site to be its current phase minus one modulo three.

| Preparation | Current fine layers | Previous coarse | Current coarse | After 1 | After 2 | After 3 |
|---|---|---|---|---|---|---|
| A | `000 000 000` | `222` | `000` | `111` | `222` | `000` |
| B | `001 010 100` | `222` | `000` | `121` | `202` | `010` |

For a direct first-step check, the nine local selector values
in B are `000 101 000`. The current-minus-previous increment
is one everywhere. Adding it gives `111 212 111`, whose
three block readings are `121`.

Thus neither the one-step nor the three-step coarse output is
determined by the specified initial pair of coarse layers.
The three-step test starts from those same two consecutive
microscopic snapshots. A preparation supplying coarse history
at a different sampling interval would require its own test.

## Exhaustive check within the preparation family

Enumerate all 512 current layer words of length nine over initial
phases 0 and 1. Set the previous layer as above. At every update,
count all three phases with neighbor multiplicities 9, 8 and 9.
Apply the microscopic tie rule and the full modulo-three memory
update. Read each block by C after each of three updates.

All eight possible initial coarse words occur. For each word,
more than one future coarse word occurs at each tested horizon:
one, two and three microscopic updates. Initializing on two
phases here only supplies counterexamples within the ternary
system; all three phases remain available during evolution.

## What the result requires of a proposed gluing law

A block phase is a well-defined reading. Autonomous block dynamics
also requires that the retained information determine its future
response. This candidate loses the placement of shifted layers,
which changes the microscopic neighborhood readings at interfaces.

A proposed additional interface observable should first distinguish
the two preparations above. Its sufficiency must then be checked
on other preparations with the same augmented coarse record.
An alternative readout, a restricted preparation class or a
different memory interval constitutes a separate closure claim.
