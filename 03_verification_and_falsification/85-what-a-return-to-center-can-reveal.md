# 85. What a return to the center can reveal

[Minimum record with a known first class](./84-one-trit-before-the-endpoint.md)

## Question

A focus undergoes two nonzero ternary displacements $u$ and $v$.
The final offset $w=u+v$ is available. The class of the first
displacement is unknown. What must a record made at the first
transfer distinguish so that the active axes of the second
transfer can always be recovered?

Assume a common coordinate frame. The record depends only on $u$.
At recovery, the available data are the record and $w$.

## Seven record values suffice

Retain the set of axes on which $u$ has a nonzero component.
Every transfer uses at least one axis, so the possible records are

$$
\{x\},\quad \{y\},\quad \{z\},\quad
\{x,y\},\quad \{x,z\},\quad \{y,z\},\quad \{x,y,z\}.
$$

Read each coordinate of the endpoint offset:

- If $w_i=+1$ or $-1$, exactly one transfer used that axis.
  The second transfer used it precisely when the first did not.
- If $w_i=0$, either both transfers were inactive on that axis
  or their signed components canceled. The record distinguishes
  these cases.
- If $w_i=+2$ or $-2$, both transfers used that axis in the
  same direction.

These rules recover every active axis of $v$ for every endpoint.

## Why a return proves that seven values are necessary

Set $w=(0,0,0)$. For each first displacement $u$, the second
displacement must be $v=-u$. Their active axes coincide.

| First displacement on a return route | Signed routes | Distinct active-axis sets |
|---|---:|---:|
| Axial | 6 | 3 |
| Edge | 12 | 3 |
| Corner | 8 | 1 |
| **Total** | **26** | **7** |

All seven sets occur at the same observed endpoint. If two
different sets shared a record value, the decoder would receive
identical data for two different required answers. Thus any record
that succeeds on every route needs at least seven distinct values.
The construction above attains the bound.

In a fixed-length ternary encoding, one trit supplies three values
and two trits supply nine. Two trits therefore suffice and one
cannot suffice under the stated observation conditions.

## Exhaustive check and physical question

For each of the 676 ordered pairs $(u,v)$, retain only the active
axes of $u$ and the offset $w$. Applying the coordinate rules
recovered the active axes of $v$ in all 676 cases.

The seven-value bound concerns axis participation. Signed routes
within one axis set can still differ. The physical question is
which center–pole relation, if any, preserves axis participation
after opposite displacements cancel.
