# 107. Orientation in joint pole readings

[Orientation classes](./104-inversion-and-cubic-rotation-of-balanced-triples.md) ·
[Minimum fixed readout](./106-minimum-fixed-readout-for-orientation-memory.md)

## What is lost when events are pooled?

The eight balanced equal-edge triples form two proper-rotation
classes of four triples each. Use the same signed coordinate frame
for both classes. Count every triple once within its class. This
defines a finite comparison without assigning physical occurrence
rates.

A pole here is one directed shell vector. A joint reading means
that two distinct directed poles occur in the same triple.

## All individual pole counts agree

Each class has four triples of three members, hence twelve pole
occurrences. Proper cubic rotations preserve each class and act
transitively on the twelve directed edge poles. Every edge pole
must therefore occur equally often within a class: exactly once.
The six axial and eight corner poles have count zero in both classes.

Consequently the two complete tables of individual pole counts
are identical. Any statistic computed solely from those tables
has the same value for both classes under this comparison.

## Two active poles determine their completion

Suppose distinct poles $u$ and $v$ are observed in one balanced
triple. Its third pole must be $w=-u-v$. There is at most one
admissible completion. In particular, a pair occurring in a
positive triple cannot also occur in a negative triple.

For example, $(0,1,-1)$ and $(-1,0,1)$ complete to $(1,-1,0)$.
This is the positive triple used in step 104. Inverting both
observed poles gives the corresponding negative triple.

Every triple contributes three unordered pairs. Unique completion
makes all 24 pairs contributed by the eight triples distinct.

| Occurrences in the four positive triples | Occurrences in the four negative triples | Unordered pole pairs |
|---:|---:|---:|
| 1 | 0 | 12 |
| 0 | 1 | 12 |
| 0 | 0 | 301 |

The direct enumeration tested all 26 individual poles and all
325 unordered pairs against both lists of four triples.
The pair counts sum to $\binom{26}{2}=325$, independently
checking coverage of the shell.

## What an observation must retain

A registered coincidence on an admissible pair identifies the
triple and its orientation in the stated frame. Counts accumulated
separately on the two poles do not establish that coincidence:
their responses could belong to different events.

The three-read minimum of step 106 concerns guaranteed decoding
with a fixed sensor selection. A specified pair can be silent
in either class. The present result instead identifies exactly
what can be inferred once two active poles are associated with
the same state. A physical application must specify how that
association is recorded and how the states are prepared.
