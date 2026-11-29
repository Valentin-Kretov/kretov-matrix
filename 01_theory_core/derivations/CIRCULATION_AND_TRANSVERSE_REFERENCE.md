# Circulation and a transverse reference

[Oriented triangle normal](./ORIENTED_TRIANGLE_NORMAL.md)  
[Orientation reference and reversal](./ORIENTATION_REFERENCE_AND_REVERSAL.md)

A directed triangle already carries a memory of traversal order.
Can this existing structure supply the orientation reference needed
to compare a shell pattern with its reverse?

## Two reversals with different consequences

Take successive triangle steps $u,v$ and write $n=u\times v$.

- **Reverse the traversal of the same path.** The corresponding steps
  are $-v,-u$. Their normal is $(-v)\times(-u)=-n$.
- **Invert every spatial displacement, preserving traversal order.**
  The steps become $-u,-v$. Their normal is $(-u)\times(-v)=n$.

The first operation changes the sense of circulation. The second
preserves its normal. These observations concern different
preparations and cannot be used interchangeably as tests of reversal.

## Which shell axes can complete the reference?

Choose the existing equilateral circuit with normal $n=(1,1,1)$.
For an identified directed displacement $p$ on another shell axis,
the ordered triple $(u,v,p)$ has signed volume

$$
J=(u\times v)\cdot p=p_x+p_y+p_z.
$$

Either pole may be used to count eligible axes: reversing $p$ changes
the sign of $J$ and preserves its magnitude.

| Absolute value of $J$ | Axes | Geometry |
|---:|---:|---|
| 0 | 3 | Edge axes in the circuit plane |
| 1 | 6 | Three face axes and three body-diagonal axes |
| 2 | 3 | Edge axes transverse to the plane |
| 3 | 1 | The body-diagonal axis parallel to the normal |

The count follows directly from the signed coordinates. A face
displacement has one nonzero entry. An edge displacement has two:
opposite signs give zero and equal signs give magnitude two. A body
diagonal has three: equal signs give magnitude three, and a mixed
triple gives magnitude one.

Thus ten axes can complete a noncoplanar ordered triple. The
parallel body-diagonal axis is uniquely identified by the largest
magnitude. Its two poles still give opposite signs.

## Why the normal cannot supply its own independent polarity

One might choose the transverse direction by setting $p=n$. For
this circuit the resulting value is $n\cdot n=3$. Reversing the
traversal then reverses the constructed $p$ along with $n$, and
the value remains three. This choice measures the squared area
factor; it cannot register a reversal relative to a retained pole.

Geometrically identifying the body-diagonal **axis** is therefore
insufficient. A sign-sensitive reading requires some physical record
of which **pole** is being used. Choosing the pole anew from the
current normal erases the distinction that the test seeks to measure.

## An internal comparison across two records

Suppose the focus retains a reference value $J_0\ne0$ formed from an
earlier ordered circuit and a physically identified transverse pole.
For a current triple, compare

$$
H=\operatorname{sgn}(J\,J_0).
$$

Using the same reflected coordinate description for both records
changes both determinant signs and preserves $H$. Inverting the
current spatial triple while retaining the earlier record changes
$H$. No external choice of handedness enters this comparison.

The construction establishes the information required for the test.
Whether the Matrix stores a transverse polarity or a previous triple,
and how that record influences a later response, remain dynamical
questions.
