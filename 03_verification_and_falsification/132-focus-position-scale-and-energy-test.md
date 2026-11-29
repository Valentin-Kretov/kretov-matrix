# 132. Focus position, scale visibility and the energy of a phase signal

[Expanding first-arrival front](./126-widening-first-arrival-front.md) ·
[Front tracking across block scales](./131-phase-front-surfing-across-block-scales.md)

## Is the same perturbation visible from every position?

Use the active background $b_x(t)=t+g\cdot x+c$ modulo three.
Here $g$ is any nonzero balanced ternary triple and $c$ is a
common phase. At preparation, shift one site's current phase by
$s=+1$ or $s=-1$. Leave its previous phase unchanged.

Partition an aligned block of side nine into 27 blocks of side
three. At both levels apply the same readout: return the unique
most frequent child phase, using the central child's phase at
a tie. Compare each output with the corresponding unperturbed
output. This test concerns the preparation snapshot.

## Exhaustive placement test

Vary the shifted site over all 729 positions, the sign over both
choices, the gradient over 26 choices and the common phase over
three choices. This gives 113,724 preparations.

| Output relative to the reference | Containing level-one block | Level-two block |
|---|---:|---:|
| Same sign as the seed | 37,908 | 0 |
| Opposite sign | 37,908 | 0 |
| Zero | 37,908 | 113,724 |

Every unperturbed level-one block contains nine sites of each
phase. Its reference output is its center phase. A single shift
makes the destination phase the unique winner with ten sites.
Relative to the center phase, that winner has each of the three
possible readings equally often as the seed position varies.

All 27 child centers have the same background phase because their
coordinate differences are multiples of three. At least 26 child
outputs retain that phase. The parent output therefore agrees
with its reference for every individual seed placement.

The analytic count and direct recursive readout agree. This
result excludes universal sign preservation at preparation under
the specified gluing rule. Later readout and other observables
are separate tests.

## Tracking, translation and feedback

Translating a preparation, its observer and its block partition
together preserves relative readings. Translating the seed within
a fixed partition changes its relation to the block center.
These operations answer different observation questions.

On the background $g=(1,-1,0)$ a focus can track first arrival
at $(n,n,0)$ for arbitrary $n$. Sampling that path at powers of
three preserves the site reading. A recursive block reading has
different inputs. Choosing where to read is also distinct from
changing an input to the evolution rule. Observer feedback would
require an explicit local interaction.

## A conditional energy exclusion

Suppose a finite conserved excess energy is additive over current
deviations, every deviating site contributes at least a fixed
positive amount $\varepsilon$, and there are no negative
contributions elsewhere. The expanding front has at least $4n+2$
deviating sites at update $n$. These assumptions imply

$$
E_{\mathrm{excess}}(n)\ge(4n+2)\varepsilon,
$$

contradicting any fixed finite initial excess on the infinite
graph. This excludes that specific energy assignment. It does
not derive an energy functional for the reversible phase rule.

The ratio $1/26$ is dimensionless. Interpreting it as a fraction
of a conserved energy requires a reference energy, a local
accounting rule and a conservation test independent of the
desired fraction. Propagation of a readable phase difference
alone supplies none of these three.
