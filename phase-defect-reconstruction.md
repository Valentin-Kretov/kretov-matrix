# Exact reconstruction of phase changes from line balances

## Question

Suppose phases change at several positions in a 27-site cell.
Can the internal balance readings identify the affected positions
and the sign of each change? The answer depends on how many sites
changed and which readings are available.

## Cell and measurement

Use the periodic cell $V=(\mathbb Z/3\mathbb Z)^3$. Its coordinates
label connections. The calculation uses no lengths, angles, or
propagation speeds.

Each site belongs to 13 three-site lines. Every line is shared by
three sites, so the cell has $27\cdot13/3=117$ distinct lines.
For a phase field $\phi$, the balance reading on a line $L$ is

$$
D_L(\phi)=\sum_{x\in L}\phi(x)\pmod 3.
$$

This is the previously defined antipodal balance measurement:
the center phase plus the phases at the two ends of its axis.
Choosing another site on the same periodic line gives the same sum.

Take complete, labeled balance snapshots before and after a change.
Let $e(x)$ be the phase change at site $x$, and let $Me$ denote the
117 differences between the snapshots. Then

$$
(Me)_L=D_L(\phi+e)-D_L(\phi)=\sum_{x\in L}e(x)\pmod 3.
$$

This identity holds on any initial background. It follows from the
chosen measurement and imposes no linearity assumption on the law
that produced the change.

## Which changes are invisible?

A change is invisible to all line readings exactly when it has
the form

$$
e(x)=a+b_1x_1+b_2x_2+b_3x_3 \pmod 3.
$$

**Proof.** Every field of this form sums to zero on every line.
For the converse, suppose all line sums vanish. Write
$g(x)=e(x)-e(0)$. Subtracting a constant preserves every line sum
because a line contains three sites. The line through $0,u,-u$
gives $g(-u)=-g(u)$. For distinct $u,v$, the third site on their
line is $-u-v$. Its line sum therefore gives
$g(u)+g(v)=g(u+v)$. The same identity for $u=v$ follows from
$2u=-u$. Hence $g$ is additive and is determined by its values
on three coordinate generators. This proves the stated form.

There are exactly 81 invisible fields:

| Invisible change | Number of fields | Changed sites per field |
|---|---:|---:|
| Zero field | 1 | 0 |
| Nonconstant affine field | 78 | 18 |
| Nonzero constant field | 2 | 27 |

For a nonconstant affine field, each trit occurs at exactly nine
sites. To see this, choose a coordinate with a nonzero coefficient.
For each of the nine settings of the other coordinates, varying the
chosen coordinate produces all three trits exactly once.

## Exact detection and reconstruction limits

**Detection.** Every nonzero change affecting at most 17 sites
alters at least one line reading. The bound is exact because an
invisible field affecting 18 sites exists.

**Reconstruction.** If at most eight sites changed, the full
measurement uniquely determines the change among all candidates
obeying that bound. If two such candidates gave identical readings,
their difference would be invisible and would affect at most
$8+8=16$ sites. The smallest nonzero invisible field affects 18.

The prior bound matters. Without a bound on the number of affected
sites, an invisible field can be added to any candidate.

## Why uniqueness first fails at nine sites

Consider two trials starting from the same background.

| Trial | Change | Number of affected sites |
|---|---|---:|
| A | Add $+1$ everywhere on the layer $x_1=1$ | 9 |
| B | Add $+1$ everywhere on the layer $x_1=-1$ | 9 |

Their difference is the field $e_A(x)-e_B(x)=x_1$. It is invisible
on every line. Consequently, both trials give exactly the same
117 labeled changes in balance readings.

There is also a direct way to see the ambiguity. Each line crossing
the layers meets each layer once and reads $+1$ in either trial.
Each line lying inside a layer reads zero in either trial, since
three equal changes sum to zero modulo three. The disturbance is
detectable, but the readings cannot say which layer changed.

## Independent computational checks

The 117-by-27 measurement matrix was generated from the periodic
connections and reduced modulo three. Its rank was 23, giving
$3^{27-23}=81$ invisible fields, in agreement with the proof.
Enumeration of the affine fields reproduced the counts 1, 78,
and 2 in the table above. All 54 signed single-site changes gave
distinct readings. The two nine-site trials gave identical readings
on all 117 lines.

## Meaning for an internal observer

Two measurement procedures now have different, explicit limits.
The 26 labeled center-relative phases determine every pairwise
phase difference in the cell. The line balances discard additional
information: an entire affine phase gradient can be invisible.
Even so, the overlap between the line readings carries enough
information to reconstruct bounded local changes exactly.

The result identifies what is available in a complete pair of
snapshots. The dynamics must still determine whether an observer
can collect those readings, how long collection takes, and whether
the changes naturally produced by the model stay localized.
