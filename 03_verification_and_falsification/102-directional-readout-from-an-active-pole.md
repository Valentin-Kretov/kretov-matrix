# 102. Directional readout from an active pole

[Directional counts at zero resultant](./101-directional-counts-at-zero-resultant.md)

## A reference supplied by the configuration

Let $A=\{n,u,v\}$ be a triple of distinct nonzero ternary vectors
with $n+u+v=0$. Use the active pole $n$ as the reference direction.
For each member of $A$, record the sign of its dot product with $n$.
Retain zero as a transverse reading. Let $D$ be the number of
positive readings minus the number of negative readings.

## Coordinate compensation fixes the possible signs

Write $k=n\cdot n$, the number of active coordinates of $n$.
Where $n_i$ is nonzero, exactly one of $u_i,v_i$ equals $-n_i$;
the other is zero. Coordinates where $n_i=0$ make no contribution
to either dot product.

Let $j$ count the active coordinates of $n$ compensated by $u$.
The three projections are therefore exactly

$$
n\cdot n=k,\qquad n\cdot u=-j,\qquad n\cdot v=-(k-j).
$$

If $j=0$ or $j=k$, the readings have signs $+,0,-$ in some order,
and $D=0$. If $0<j<k$, both other projections are negative and
$D=-1$. Reversing the reference alone reverses $D$.
Reversing both the triple and its reference preserves every dot
product. This is how a relative orientation can survive inversion
of the whole configuration.

For an axial reference, $k=1$ makes shared compensation impossible.
For a corner reference, every coordinate is active. If one other
member supplied no compensation, it would be the zero vector,
which is excluded. Every active corner reference therefore gives
$D=-1$. An active edge admits both outcomes.

## Exhaustive checks

Enumerate the 44 balanced triples. For each, use each of its three
members as reference, giving 132 active-reference cases.

| Active reference | $D=-1$ | $D=0$ | $D=+1$ |
|---|---:|---:|---:|
| Axial | 0 | 48 | 0 |
| Edge | 36 | 24 | 0 |
| Corner | 24 | 0 | 0 |
| **Total** | **60** | **72** | **0** |

As a cross-check, include all 26 shell references for every triple.
A balanced triple cannot contain both ends of one pole pair.
The following three relations therefore partition all cases.

| Reference relation | $D=-1$ | $D=0$ | $D=+1$ |
|---|---:|---:|---:|
| Reference belongs to the triple | 60 | 72 | 0 |
| Opposite reference belongs to the triple | 0 | 72 | 60 |
| Neither end belongs to the triple | 96 | 688 | 96 |
| **Total** | **156** | **832** | **156** |

The column totals recover step 101. These are configuration counts;
assigning occurrence rates requires a preparation rule.

## Consequence for the weak-mixing comparison

Reading along an active axial pole gives zero signed count for
every balanced triple containing that pole. Hence that specific
readout cannot supply a nonzero directional asymmetry from the
axial shell fraction $6/26$ alone. Active edge and corner references
can supply a signed count under the stated condition. Connecting
either result to a measured angular distribution requires an
independently justified rule selecting the reference in each event.
