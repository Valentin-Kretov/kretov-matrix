# The Ternary Period of 1/26 and the Proposed Cell Cycle

[Axioms and postulates](../AXIOMS_AND_POSTULATES.md) · [Lexicon](../../02_ontology_and_lexicon/LEXICON_TABLE.md)

The ternary cell has three independent coordinate positions, each with three allowed values. Removing the central site from the count leaves $3^3-1=26$ shell sites. The center-to-shell count ratio is therefore $R=1/(3^3-1)$. Its base-three digit sequence can be derived directly from this denominator.

## 1. Why the shortest period is exactly three

A block `001` repeated after the ternary point places a digit of value one at positions $3,6,9,\ldots$. Its value is

$$
(0.\overline{001})_3
=\sum_{j=1}^{\infty}3^{-3j}
=\frac{1}{3^3-1}
=\frac{1}{26}.
$$

To establish the *shortest* period, consider a repeating block of length $p$ and integer value $b$. Its infinite repetition has value $b/(3^p-1)$. For this to equal $1/26$, the integer $3^p-1$ must be divisible by 26. For $p=1,2,3$, the values are $2,8,26$. The first admissible length is three, and the block value is one. Written in three ternary places, that block is `001`.

## 2. The three states that generate the digits

Long division supplies an exact update rule. Let $r_n$ be the remainder before a digit is generated, starting with $r_0=1$. Multiplying the remainder by the base and dividing by 26 determines both the next digit $d_{n+1}$ and the next remainder:

$$
3r_n=26d_{n+1}+r_{n+1},
\qquad 0\le r_{n+1}<26.
$$

| Step | Current remainder | Three times the remainder | Emitted digit | Next remainder |
|---:|---:|---:|---:|---:|
| 1 | 1 | 3 | 0 | 3 |
| 2 | 3 | 9 | 0 | 9 |
| 3 | 9 | 27 | 1 | 1 |

After step 3 the remainder is again 1. The same deterministic calculation therefore repeats indefinitely. The coefficients come directly from the coordinate alphabet size and the shell count. No threshold was adjusted to obtain the sequence.

The table distinguishes an observable output from the state that generated it. Observing a single `0` does not reveal whether the current remainder was 1 or 3. Recording the remainder distinguishes the two phases. On this three-state orbit, even the predecessor of each remainder is unique. Reading only the emitted digit discards phase information that remains available in the arithmetic state.

## 3. What would establish a physical three-tick cycle?

The manuscript interprets the output as two accumulation stages followed by one release. A physical realization of that proposal needs three identifiable phases of the cell. Denote them by $s_0,s_1,s_2$, let $U$ be the cell update, and let $h$ report a specified release observable. An exact three-tick realization would satisfy

$$
U(s_0)=s_1,\qquad U(s_1)=s_2,\qquad U(s_2)=s_0
$$

with distinct states and observed outputs

$$
\bigl(h(s_0),h(s_1),h(s_2)\bigr)=(0,0,1).
$$

Here `0` and `1` label the absence or presence of the specified release event. Other state variables can retain their full ternary, spatial, or continuous structure.

To establish **accumulation**, an evolution law must identify the stored quantity and show how its value changes during the first two updates. To establish **release**, the law must specify what leaves the cell on the third update and what remains. A recorded output pattern `001` alone cannot distinguish accumulation from a gate that opens every third tick.

The arithmetic result is complete: the shell count fixes the denominator, and ternary division fixes the shortest digit period and its remainder orbit. The physical question is now precise: which cell variable, if any, distinguishes the two silent phases and returns to its initial state after the release?
