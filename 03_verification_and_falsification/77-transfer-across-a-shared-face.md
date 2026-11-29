# 77. Where the first transfer lands at a shared face

[Shared-pole return](./76-shared-pole-return.md) ·
[Directional memory test](./DIRECTIONAL_MEMORY_TEST.md)

## Contact geometry

Take two ternary cells centered at $O=(0,0,0)$ and $C=(2,0,0)$.
Their shared face consists of nine sites in the plane $x=1$.
An impulse arrives from $O$ at the middle site $G=(1,0,0)$.

Write its outgoing displacement from $G$ as $(a,b,c)$.
Each coordinate belongs to $\{-1,0,+1\}$, and the displacement
$(0,0,0)$ is excluded. The destination is $(1+a,b,c)$.
Its first coordinate gives three geometrically distinct outcomes:

- **Minus.** The destination lies at $x=0$, in the first cell alone.
- **Zero.** It lies at $x=1$, on the face shared by both cells.
- **Plus.** It lies at $x=2$, in the second cell alone.

The zero outcome means motion within the common face.
The impulse can change sites while its axial displacement is zero.

## Exact counts and shares

For $a=-1$ or $a=+1$, all nine choices of $(b,c)$ are allowed.
For $a=0$, eight remain after excluding the zero displacement.
Under the axial-class rule, an axial arrival can leave along any
of the six axial directions. Four of those lie in the shared face.

| First outgoing transfer from G | Minus | Zero | Plus |
|---|---:|---:|---:|
| Available directions in the full shell | 9 | 8 | 9 |
| Share under equal full-shell division | $9/26$ | $8/26$ | $9/26$ |
| Available directions under axial-class routing | 1 | 4 | 1 |
| Share under equal axial-class division | $1/6$ | $4/6$ | $1/6$ |

The shares are normalized to the quantity arriving at $G$.
Both rules give equal totals on either side of the common face.
They differ in where those totals land.

## Eight sites that distinguish the two rules

On the plus side, $(2,0,0)$ is the second core. The other eight
destinations are shell sites of the second cell. None belongs to
the first cell. Define $L$ as the total share delivered directly
from $G$ to these eight sites in the first outgoing transfer.

Under full-shell division, each site receives $1/26$, giving

$$
L=\frac{8}{26}=\frac{4}{13}.
$$

Under axial-class division, reaching any of the eight sites would
require a positive axial displacement together with a nonzero
transverse displacement. That route changes the incoming radial
class. The sole allowed plus-side destination is the core $C$, so

$$
L=0.
$$

## Consequence for the manuscript

Transfer to a site belonging to the second shell can occur within
the common face under either rule. Direct transfer to a shell site
belonging exclusively to the second cell distinguishes the rules.

If the shared-pole mechanism requires $L>0$ at the first split,
axial-class routing fails that requirement. Many allocations can
give $L>0$, so this condition alone does not fix $L=4/13$.

The remaining question concerns the origin of the shell response.
Does the original split at $G$ directly populate those eight sites,
or can their excitation arise later through the response of $C$?
A reading that combines both contributions cannot determine $L$.
