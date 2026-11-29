# Distinguishing complete polarity reversal

[Relative polarity](./RELATIVE_POLARITY_FROM_GEOMETRY.md)  
[Three-axis relation](./THREE_AXIS_RELATION.md)

For a connected set of active axes, pairwise comparisons determine
the directed shell pattern up to one common reversal. What additional
observation distinguishes the two possibilities?

## One ternary reading

Take three identified active axes in a retained order $(i,j,k)$.
Their directed contributions are $v_i=x_i p_i$, where $p_i$ is a
chosen pole and $x_i$ its signed imbalance. Renaming that pole changes
both factors' signs and leaves $v_i$ unchanged.

In a fixed orientation convention, form

$$
T=\det(v_i,v_j,v_k).
$$

Reversing all three contributions gives $-T$. Its sign takes the
values $-,0,+$. If $T\ne0$, one measured sign selects exactly one
of the two candidates left by the pairwise records. If $T=0$, both
candidates give zero. Thus this test requires a noncoplanar triple.

Connectivity matters: if the comparison graph has several components,
one triple sign can constrain their reversals without necessarily
determining all of them.

## Which shell triples qualify?

Choose one pole from each of the 13 axes and take the absolute
determinant for every unordered triple. Its magnitude is independent
of pole choices and ordering. Exact integer enumeration gives:

| Absolute determinant | Axis triples |
|---:|---:|
| 0 | 40 |
| 1 | 145 |
| 2 | 79 |
| 3 | 12 |
| 4 | 10 |
| **Total** | **286** |

The orientation test uses ordinary spatial volume in axial lattice
units. In particular, the 12 triples with magnitude three are valid
spatial witnesses. Reducing the determinant modulo three would turn
their readings into zero. Balanced ternary coordinates and modular
incidence serve different purposes here.

## Put the orientation reference inside the Matrix

A signed determinant on paper uses a choice of handedness. To specify
what an internal focus could observe, let it retain an ordered,
noncoplanar reference triple $(r_1,r_2,r_3)$. Define

$$
H=\operatorname{sgn}\!\left[
  \det(v_i,v_j,v_k)\,\det(r_1,r_2,r_3)
\right].
$$

A common rotation preserves both determinants. A common reflection
reverses both signs and preserves their product. No external choice
of right-handed coordinates affects $H$.

| Change in the preparation | Effect on nonzero $H$ |
|---|---|
| Reverse all measured contributions; retain the reference | Sign reverses |
| Reverse the measured contributions and the reference together | Sign is preserved |
| Exchange two measured axis records; retain the reference order | Sign reverses |

The last row explains why the receiver must preserve the identities
and order of the three records. A changed ordering can otherwise
imitate a physical reversal.

## Scope

The shell supplies noncoplanar triples and the geometry needed to
compare them. The receiver must supply a physically identifiable
reference stable across the observations. A stored earlier orientation
is one candidate; its storage and subsequent use require a dynamical
law.

This yields a test of memory: reverse the current shell pattern while
preserving the proposed record, then repeat with the record reversed
as well. Pairwise shell observations coincide in both trials.
An orientation-sensitive response should distinguish the preparations
according to $H$.
