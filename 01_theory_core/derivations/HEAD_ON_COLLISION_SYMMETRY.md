# Plane Selection in an Axial Head-On Collision

[Theory map](../../THEORY_MAP.md) · [Oriented triangle normal](./ORIENTED_TRIANGLE_NORMAL.md) · [Capture and reversibility](./CAPTURE_AND_REVERSIBILITY.md)

Consider two pulses arriving simultaneously at the origin along the opposite axial displacements $(1,0,0)$ and $(-1,0,0)$. Can their collision select one equilateral shell triangle for subsequent circulation? The answer depends on the symmetry of the complete preparation, including the histories carried by the pulses.

## 1. Specify the preparation

Let $R$ be a quarter-turn about the incoming axis:

$$
R(x,y,z)=(x,-z,y).
$$

Both incoming displacement vectors are individually fixed by $R$. Prepare equal pulse quantities and require the complete initial state $s$ to satisfy $Rs=s$. This includes the pulse histories, the internal state of the site, and any surrounding sites or boundary conditions that affect the evolution. Equal incoming quantities alone do not guarantee this condition. For example, a stored transverse direction in either pulse could distinguish two otherwise equivalent preparations.

Let $F$ denote one deterministic update of the complete state. Assume the update respects this rotation:

$$
F(Rs')=R F(s')
$$

for every admissible state $s'$. This assumption concerns how the law transforms when the preparation is rotated. It leaves its dynamics free to be nonlinear.

## 2. The four triangle planes form one orbit

An equilateral triangle built from three edge-class links has a normal of the form $(\pm1,\pm1,\pm1)$. To identify its plane orientation without choosing a circulation direction, identify $n$ with $-n$. Each of the four plane orientations then has a unique representative with first component $+1$.

| Quarter-turns | Representative normal |
|---:|---|
| 0 | $(1,1,1)$ |
| 1 | $(1,-1,1)$ |
| 2 | $(1,-1,-1)$ |
| 3 | $(1,1,-1)$ |
| 4 | $(1,1,1)$ |

No candidate plane orientation is fixed by a single quarter-turn. Choosing a particular triangle would also choose its plane, so the obstruction already occurs before choosing a vertex sequence or a direction of circulation.

## 3. The symmetry persists through every update

If $Rs=s$, then

$$
R F(s)=F(Rs)=F(s).
$$

Applying the same argument repeatedly gives $R F^k(s)=F^k(s)$ for every finite update count $k$. Suppose the evolved state contained exactly one equilateral circulating triangle. Rotating the state would carry that triangle to a different plane orientation. The rotated state would then differ from the original state, contradicting the equality above.

**Result.** A quarter-turn-invariant preparation under a deterministic quarter-turn-equivariant law cannot produce a unique equilateral triangular orbit. This conclusion permits outcomes with no such orbit and outcomes with several symmetry-related orbits. Symmetry alone does not determine how much of the incoming quantity enters circulation.

## 4. A test that distinguishes physical memory from update-order bias

Run the collision with identical boundary conditions under the quarter-turn. Record completed directed circuits and group them by the four plane orientations above. Use the same observable and observation interval for every orientation. Under the stated assumptions, the four totals must agree. Zero in all four classes is a valid result.

If one plane is selected, rotate the complete preparation and inspect the first update at which the symmetry relation fails. In particular, check whether the implementation resolves simultaneous arrivals by processing the first channel in a stored list. Such ordering supplies a preferred direction unless its effect cancels in the completed update.

Then repeat with an explicitly specified incoming history that distinguishes one transverse direction. Rotate that history together with the rest of the preparation. If the law respects cubic symmetry and a unique plane is selected, rotating the preparation must rotate the selected plane with it. This paired trial tests whether the selection follows a physical state variable.

## 5. Consequence for the formation mechanism

Directional memory can sustain a prepared triangle. Forming a single triangle in the axial collision additionally requires a source of plane selection. A candidate mechanism must identify the symmetry-breaking information present at capture and show how the local update reads it. Possibilities within the existing research program include a prior link carried by a pulse or a directional state left in the surrounding lattice. Each requires a specified preparation and evolution rule.

A stochastic law would pose a different test: individual events could select one plane while the distribution over equally prepared trials remains invariant. No stochastic mechanism is assumed in the deterministic result above.
