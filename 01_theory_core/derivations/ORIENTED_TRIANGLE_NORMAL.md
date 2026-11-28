# Conserved Orientation of an Equilateral Shell Triangle

[Two-link memory and triangle closure](./TWO_LINK_MEMORY_AND_TRIANGLE_CLOSURE.md) · [Cubic symmetry and triangle turns](./CUBIC_SYMMETRY_AND_TRIANGLE_TURNS.md) · [Capture and reversibility](./CAPTURE_AND_REVERSIBILITY.md)

Use axial lattice steps as the length unit. Let $u$ and $v$ be two consecutive displacements on an equilateral shell triangle. They satisfy

$$
u\cdot u=v\cdot v=2,\qquad u\cdot v=-1.
$$

The closing displacement is $w=-u-v$. Define $n=u\times v$ using a fixed right-handed ordering of the lattice axes. The vector $n$ records the oriented plane of the two steps. Its magnitude is twice the triangle's area in lattice units.

## 1. The normal belongs to a finite set fixed by the shell

Since $u$ and $v$ have integer coordinates, so does $n$. Its squared length is

$$
n\cdot n=(u\cdot u)(v\cdot v)-(u\cdot v)^2=4-1=3.
$$

The only way three integer squares can sum to three is $1+1+1$. Hence every component of $n$ is either $-1$ or $+1$. The eight possible oriented normals point along the body diagonals of the cube. Opposite normals specify the same plane orientation in space with opposite traversal senses. The area of each triangle is $\sqrt{3}/2$ in square axial steps.

These eight directions follow from the equilateral edge geometry. No independent orientation variable has been added to the two-link state.

## 2. The closing update preserves the signed normal

After one update the ordered memory pair becomes $(v,w)$. Its normal is

$$
v\times w=v\times(-u-v)=-v\times u=u\times v=n.
$$

The same calculation applies at the next vertex. Reversing the route replaces the consecutive steps $(u,v)$ by $(-v,-u)$ and gives

$$
(-v)\times(-u)=-n.
$$

Thus the signed normal is constant on a directed circuit and changes sign under reversal. The current position $x$ supplies the location of the plane: its points $y$ satisfy $n\cdot(y-x)=0$.

## 3. Recovering the previous and next steps

Given the last displacement $v$ and the signed normal $n$, the vector triple product gives

$$
v\times n
=v\times(u\times v)
=(v\cdot v)u-(v\cdot u)v
=2u+v.
$$

Both adjacent displacements are therefore recoverable:

$$
u=\frac{v\times n-v}{2},
\qquad
w=-\frac{v\times n+v}{2}.
$$

The factor two comes from the squared edge length. For an admissible state both formulas return integer shell displacements exactly.

For each fixed edge displacement $v$, the condition $n\cdot v=0$ allows four of the eight signed normals: the two nonzero coordinates of $v$ impose one sign relation, and the remaining sign is free. The four admissible preceding steps found from the shell geometry give distinct normals because the inverse formula recovers $u$ uniquely. Thus the four normals distinguish exactly the four histories relevant to the closing turn.

Under a cube symmetry represented by an orthogonal matrix $g$, the normal transforms as $n'=\det(g)\,g n$. This sign matters for reflections. Treating the normal as an ordinary displacement vector under reflection would give the wrong reconstructed turn.

## 4. Exact check on a directed route

Take

$$
u=(-1,1,0),\qquad v=(0,-1,1),\qquad w=(1,0,-1).
$$

The following records give a direction-sensitive check for a simulation:

| Consecutive steps | Signed normal |
|---|---|
| $(u,v)$ | $(1,1,1)$ |
| $(v,w)$ | $(1,1,1)$ |
| $(w,u)$ | $(1,1,1)$ |
| $(-v,-u)$ on the reversed route | $(-1,-1,-1)$ |

Recording only the unsigned plane would merge the forward and reverse records. Recording $(x;v,n)$ preserves the position, the last link, and the information needed to reconstruct the next turn. On the equilateral closing orbit it is an exact alternative representation of $(x;u,v)$.

The conserved normal characterizes an orbit once the closing rule operates. It does not determine how a collision selects that orbit, whether the excitation survives perturbations, or whether the geometric area corresponds to a physical angular momentum. Those questions require the collision law and a defined physical observable.
