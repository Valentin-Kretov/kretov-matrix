# Dimension of the Recursively Retained Shell

[Axioms and postulates](../AXIOMS_AND_POSTULATES.md) · [Lexicon](../../02_ontology_and_lexicon/LEXICON_TABLE.md)

The manuscript assigns a dimension $D=\ln(26)/\ln(3)$ to a recursive construction based on the ternary cell. This derivation identifies the set to which that value belongs and the additional premise needed to obtain it.

## 1. Recursive premise

Start with one cube of side length 1. Divide each edge into three equal intervals. The resulting 27 congruent subcubes can be indexed by the ternary triples $(x,y,z)\in\{-1,0,+1\}^3$ according to the positions of their centers.

Retain the 26 subcubes whose index differs from $(0,0,0)$. Apply the same subdivision and selection to every retained subcube at every subsequent level. Let $K_n$ be the union of the retained closed subcubes at level $n$, with $K_0$ the original cube. The limiting shell set is

$$
K=\bigcap_{n=0}^{\infty}K_n.
$$

The local cell axiom supplies the 27 positions. Repeating the shell selection at every scale is a further premise from the manuscript. The calculation below applies to that recursive selection.

## 2. Exact finite-level counts

Each retained parent contributes 26 children, each with one third of its parent's side length. If $N_n$ is the number of retained subcubes and $\ell_n$ is their side length, then

$$
N_0=1,\qquad N_{n+1}=26N_n,\qquad
\ell_0=1,\qquad \ell_{n+1}=\frac{\ell_n}{3}.
$$

Hence $N_n=26^n$ and $\ell_n=3^{-n}$. Distinct subcubes have disjoint interiors, so their volumes add.

| Level $n$ | Retained subcubes $N_n$ | Side length $\ell_n$ | Retained volume |
|---:|---:|---:|---:|
| 0 | 1 | $1$ | $1$ |
| 1 | 26 | $1/3$ | $26/27$ |
| 2 | 676 | $1/9$ | $676/729$ |
| $n$ | $26^n$ | $3^{-n}$ | $(26/27)^n$ |

At every finite level the retained volume is positive. It tends to zero as the recursion continues. The limiting set still contains points: for example, each original corner belongs to a retained corner subcube at every level.

## 3. Box-counting dimension

Let $M(\varepsilon)$ be the minimum number of axis-aligned cubes of side $\varepsilon$ needed to cover $K$. At $\varepsilon=\ell_n$, the $26^n$ retained level-$n$ subcubes give an upper bound:

$$
M(\ell_n)\leq 26^n.
$$

For a lower bound, every retained level-$n$ subcube contains a point of $K$: choose one of its corners and follow the nested corner subcubes. A covering cube of side $\ell_n$ meets at most three closed level-$n$ grid intervals per coordinate, including contacts at endpoints. It can therefore meet at most $3^3=27$ level-$n$ grid cubes. Covering $K$ requires

$$
\frac{26^n}{27}\leq M(\ell_n)\leq 26^n.
$$

The fixed factor 27 disappears in the logarithmic limit. Consecutive grid scales differ by the fixed factor 3, so monotonicity of the covering number gives the same limit at intermediate scales. Thus

$$
D=\lim_{\varepsilon\to0}
\frac{\ln M(\varepsilon)}{\ln(1/\varepsilon)}
=\lim_{n\to\infty}\frac{n\ln26}{n\ln3}
=\frac{\ln26}{\ln3}.
$$

The dimension deficit relative to the ambient cube is

$$
\Delta D=3-D=\frac{\ln(27/26)}{\ln3}.
$$

## 4. Exact connection to the center-to-shell ratio

The cell has center-to-shell count ratio $R=1/26$. Consequently $27/26=1+R$, and the preceding result becomes

$$
\Delta D=\frac{\ln(1+R)}{\ln3},
\qquad
3^{\Delta D}=1+R.
$$

This connects two quantities from the manuscript without a fitted coefficient. The retained volume also has an exact expression in terms of the observation scale:

$$
\operatorname{Vol}(K_n)
=\left(\frac{26}{27}\right)^n
=\ell_n^{\Delta D}.
$$

Thus $\Delta D$ has a specific geometric meaning: it is the exponent governing the decrease in retained volume along the ternary subdivision scales.

## 5. Physical interpretation and its boundary

The active center is a site to which the model assigns a role in transfer. The central subcube is a three-dimensional region selected by the subdivision rule. These objects have different definitions. Omitting the central subcube from the next round of subdivision makes no assertion about the excitation, energy, or activity of the central site.

The proof establishes the box-counting dimension of $K$. Applying that dimension to physical space requires an observable whose measured support follows the same 26-of-27 selection across scales. If the selection holds over only finitely many levels, the finite-scale prediction is the volume law in Section 4. An infinite-scale limit is an additional physical hypothesis.
