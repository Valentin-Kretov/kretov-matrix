# When Two Incoming Links Determine an Equilateral Triangle

[Head-on collision symmetry](./HEAD_ON_COLLISION_SYMMETRY.md) · [Two-link closure](./TWO_LINK_MEMORY_AND_TRIANGLE_CLOSURE.md) · [Oriented triangle normal](./ORIENTED_TRIANGLE_NORMAL.md)

Two simultaneous arrivals can supply geometric information that a head-on axial collision lacks. The relevant information is the relative direction of their last links. The following criterion identifies exactly when the collision site and the two source sites already form an equilateral triangle of allowed lattice links.

## 1. A closure criterion for simultaneous arrivals

Let the collision occur at $x$. Suppose the pulses arrive along distinct edge-class displacements $u$ and $v$, so their previous sites are $A=x-u$ and $B=x-v$. In axial step units,

$$
|u|^2=|v|^2=2.
$$

The third side, directed from $A$ to $B$, is $B-A=u-v$. Its squared length is

$$
|u-v|^2=4-2u\cdot v.
$$

Consequently, the three sites form an equilateral triangle of side $\sqrt{2}$ exactly when $u\cdot v=1$. This condition also establishes that the third side is an allowed shell link: an integer triple of squared length two has two entries of magnitude one and one zero.

The two inputs and their common endpoint now identify all three vertices. No plane-selection parameter is needed for this preparation.

## 2. Connection to the directed orbit

The two traversals starting at the collision site have the following displacements:

| Circuit | First link | Second link | Third link |
|---|---|---|---|
| $x\to A\to B\to x$ | $-u$ | $u-v$ | $v$ |
| $x\to B\to A\to x$ | $-v$ | $v-u$ | $u$ |

For the first circuit, the first two successive displacements satisfy

$$
(-u)\cdot(u-v)=-2+1=-1.
$$

They therefore meet the equilateral turn condition of the two-link closure rule. Their closing displacement is $-(-u+u-v)=v$, precisely the link from $B$ back to $x$.

For example, take $u=(1,1,0)$ and $v=(1,0,1)$. Then $u-v=(0,1,-1)$. The oriented normal of the first circuit is
$(-u)\times(u-v)=u\times v=(1,-1,-1)$. Reversing the traversal changes its sign.

## 3. How many input pairs meet the criterion?

Fix $u=(1,1,0)$. An edge-class vector $v$ with $u\cdot v=1$ must share exactly one of the two occupied coordinates of $u$, with the same sign. Its other occupied coordinate must be the third axis, where either sign is possible. This gives four choices for $v$.

Cubic symmetry gives the same count for each of the 12 possible first directions. At a fixed collision site there are therefore $12\cdot4=48$ ordered input pairs, or **24 unordered pairs**. Each unordered pair identifies one equilateral triangle through that site. This independently recovers the 24 equilateral triangles found by [enumerating three-transfer returns](../../04_computational_and_it_sdk/examples/verify_return_paths.py).

## 4. A plane can be determined while the circulation sense remains open

In the example above, reflection exchanging the $y$ and $z$ coordinates about the collision site interchanges $u$ and $v$. It preserves the unordered pair of source sites and exchanges the two circuits in the table. Every qualifying pair is related to this example by a cubic symmetry.

Suppose the pulses are identical, the full preparation is invariant under that interchange, and the deterministic update respects reflections. Selecting just one of the two directed circuits would then break a symmetry of the complete input. The plane and vertices are fixed by the incoming geometry; a unique sense of circulation requires some further distinction in the prepared state or a different dynamical assumption.

## 5. Test of a proposed collision rule

Prepare the same pair of incoming links twice, reversing only the order in which their records are supplied to the simulation. For simultaneous indistinguishable arrivals, the physical outcome must be independent of this bookkeeping order. Record the outgoing quantity on each link and track both directed circuits through their first complete return.

A second trial can introduce a physically specified difference between the pulses, such as an independently prepared incoming history. Exchange the complete histories between the two reflection-related inputs. Under a reflection-equivariant update and correspondingly reflected surroundings, any orientation preference must reverse with the preparation.

The geometric result supplies a candidate contour directly from the collision data. Whether either pulse enters that contour, how much quantity it carries, and whether it completes further circuits remain predictions to be obtained from the interaction law.
