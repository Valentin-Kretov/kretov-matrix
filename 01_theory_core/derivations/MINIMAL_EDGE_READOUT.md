# Six edge-axis readings recover the complete ternary state

[Hidden states of the quartet readout](./HIDDEN_STATES_OF_QUARTET_READOUT.md)  
[Projective incidence](./PROJECTIVE_INCIDENCE_OF_THIRTEEN_AXES.md)

Each of the 13 axes carries one trit. Suppose the receiver retains
the lowest trit of every quartet sum. These records leave 729
possible input states for each attainable output. Which six
additional readings suffice to distinguish them?

Read all six edge axes directly. The other seven trits can then be
recovered from the existing quartet records. All arithmetic below
is in $\mathbb F_3$, with balanced representatives $-,0,+$.
For signed pole differences, use the same pole convention in the
direct and quartet readings.

## 1. Recover the four body-diagonal axes

Write $L_n$ for the quartet of axes satisfying $n\cdot v=0$ modulo
three and $b_n$ for its recorded sum. Consider $n=(1,1,1)$.
Its quartet contains the following axes:

$$
[1,1,1],\quad [1,-1,0],\quad [1,0,-1],\quad [0,1,-1].
$$

The first is the body diagonal itself; the other three are edge
axes. Subtract their three known trits from $b_n$. The remainder
is the trit on the body diagonal. Changing coordinate signs gives
the same construction for each of the four body diagonals.

## 2. Recover the three face axes

Let $F_x,F_y,F_z$ be the trits on the three coordinate axes.
The quartet with normal $e_x=(1,0,0)$ consists of the two face
axes in the $yz$ plane and its two edge diagonals. Subtract the
two known edge readings from $b_{e_x}$ and call the result $s_x$.
Applying the same operation in the other two planes gives

$$
s_x=F_y+F_z,\qquad s_y=F_x+F_z,\qquad s_z=F_x+F_y.
$$

Since $-2=1$ modulo three, the solution is

$$
F_x=s_x-s_y-s_z,\qquad
F_y=s_y-s_x-s_z,\qquad
F_z=s_z-s_x-s_y.
$$

For example, $s_x-s_y-s_z=-2F_x=F_x$. Thus the face readings
are recovered using only signed ternary sums.

## 3. Why six is the exact minimum

For any fixed attainable quartet record, there are $729=3^6$
possible inputs. Five additional trits have only $3^5=243$
joint values. They cannot distinguish all members of even one
such class.

The construction above distinguishes every input using six trits.
It follows that, within each class of 729 states, every assignment
to the six edge axes occurs exactly once. Knowing the quartet
record and the edge trits fixes the entire shell-axis record.

| Axis class | Number | Source of its trits |
|---|---:|---|
| Edge axes | 6 | Direct readings |
| Body-diagonal axes | 4 | One quartet sum minus three edge readings |
| Face axes | 3 | Three pair sums after edge subtraction |

Only seven of the thirteen quartet sums enter this reconstruction:
four with body-diagonal normals and three with face normals. Together
with the six edge trits, they give a complete 13-trit description.
The remaining six quartet sums can be recomputed and compared with
the recorded values as consistency checks.

## Scope

The shell geometry supplies the distinguished class of six edge
axes. The readout theorem establishes what an observer can recover
if those six signals and the specified quartet sums are available.
It leaves open whether the Active Zero has physical access to them.
The result concerns one trit per axis; common changes at both poles
of a pair require separate observables.
