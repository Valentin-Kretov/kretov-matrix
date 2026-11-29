# 108. One coincidence count recovers all eight triple frequencies

[Joint pole readings](./107-orientation-in-joint-pole-readouts.md)

## Observation conditions

Each event contains exactly one of the eight balanced equal-edge
triples in a common labeled frame. Let $h_T$ count the events
containing triple $T$. Allow arbitrary nonnegative integer counts,
including zero. For each directed edge pole $v$, record the total
number $m_v$ of events in which it was active. Assume exact counts.

What part of the eight-entry histogram can these twelve totals
recover, and what additional observation completes it?

## The single ambiguity in separate pole counts

Each directed edge pole occurs in exactly one positive triple $P$
and one negative triple $M$. Its count is therefore

$$
m_v=h_P+h_M.
$$

Represent each triple by a vertex and each pole by a link between
its two triples. Every vertex has three links. Two different
triples cannot share two poles, since two poles fix the third.
Each positive triple thus links to three distinct negative triples.
The fourth negative triple is its full inverse and shares no pole
with it.

This graph is connected. Any two positive triples have at least
two negative neighbors in common, and every negative triple has
a positive neighbor.

Now compare two histograms giving the same pole totals. Along
every link the two endpoint changes must sum to zero. Connectivity
forces one common change $t$ on all positive triples and $-t$
on all negative triples. Conversely, every such shift preserves
all twelve totals whenever the shifted counts remain nonnegative.

This proves that the real incidence matrix has rank seven.
For a particular integer record, nonnegativity can already force
a unique answer. Separate counts cannot guarantee uniqueness
for all records: one event of each positive triple gives exactly
the same pole totals as one event of each negative triple.

## A fixed coincidence completes the record

Choose any admissible pair of distinct directed poles $u,v$.
Count the events in which both occur. This counter reads precisely

$$
c_{uv}=h_{\{u,v,-u-v\}}.
$$

For example, select $(0,1,-1)$ and $(-1,0,1)$. Their common
event necessarily includes $(1,-1,0)$. One counter for this
particular pair can be used throughout the series.

Its value fixes one vertex count. Across any incident link,
subtract that known count from the pole total to recover the
neighboring vertex count. Continue along links until all eight
counts are known. Connectivity guarantees completion. Zero on
the coincidence counter is also informative: it fixes the
selected triple's count at zero.

Thus one admissible coincidence counter is sufficient, and the
ambiguity example proves that one is the minimum number of
additional such counters for guaranteed recovery.

## Independent finite check

Build the twelve-by-eight incidence matrix from the vectors.
Its exact rank is seven. Appending the count of any one of the
eight triples raises the rank to eight. Each such appended count
can be obtained from any of that triple's three pole pairs.

Separately, enumerate every histogram with total count from
zero through eight. Record its twelve pole totals, then append
one fixed admissible coincidence count.

| Record retained | Distinct records among 12,870 histograms |
|---|---:|
| Twelve separate pole totals | 12,375 |
| Same totals and one fixed coincidence count | 12,870 |

The algebraic argument applies at any event count. The result
recovers the histogram under the stated preparation and readout
conditions. Different event orders with the same histogram
remain indistinguishable.
