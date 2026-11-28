# Kretov Matrix — Executive Summary

[Project overview](./README.md) · [Обзор на русском](./docs/ru/README.md)

The Kretov Matrix proposes that the same local cell can support both the transmission of a pulse and its confinement in a circulating state. The manuscript associates transmission with light and persistent circulation with mass. Its starting structure is a cubic neighborhood described by three signed ternary coordinates. The geometry determines where a pulse can go. A physical account must also determine what happens when it arrives.

## The cell and its neighbors

Each coordinate relative to a chosen center takes one of three values: $-1$, $0$, or $+1$. The resulting $3^3=27$ sites comprise one center and 26 shell sites. This gives the notation **0–26–27**: the zero is the center's coordinate label, 26 is the shell count, and 27 is the whole-cell count.

The shell contains 6 face centers, 12 edge midpoints, and 8 vertices at distances of $1$, $\sqrt{2}$, and $\sqrt{3}$ axial steps. Inversion pairs its sites along 13 lines through the center. Each lattice site can itself serve as the center of a translated cell. For two centers one axial step apart, their neighborhoods share 18 sites. At two axial steps apart, they share a nine-site face. A propagation rule must specify which displacement constitutes one update.

## Results and their premises

| Premise | Derived result | Scope |
|---|---|---|
| One center and 26 shell sites | The center-to-shell count ratio is $R=1/26$. | Exact count for one cell. |
| A unit transfer is divided equally among all 26 outward channels. | The face, edge, and vertex classes receive $3/13$, $6/13$, and $4/13$ of the transfer. | Equal allocation across the three distance classes is a physical postulate. |
| Destination offsets are weighted by those equal shares. | The mean squared projection is $9/13$ along any unit direction. The fourth moment is $9/13$ along a coordinate axis and $27/26$ along a face diagonal. | Cubic direction dependence is detectable in a single transfer even when all second-moment measurements agree. Lengths are expressed in axial steps. |
| At every subdivision, each retained cube keeps its 26 shell children at one third of its side length. | The limiting retained set has box-counting dimension $D=\ln(26)/\ln(3)$. Its deficit obeys $3^{3-D}=1+R$. | The dimension belongs to the recursively selected set. Identifying a physical observable with this set requires independent justification. |
| The ratio $R$ is written in base three. | Its shortest digit period is `001`. The successive division remainders are $1,3,9$, then $1$ again. | The two zero outputs arise from distinguishable arithmetic states. A physical three-tick cycle requires a cell variable that distinguishes those phases. |

## The unresolved physical mechanism

The manuscript proposes that elapsed time counts lattice updates, that a propagating excitation can enter a persistent circulation, and that occupied channels can redirect a passing pulse. The central open question is whether **one local update rule** produces these behaviors under specified initial conditions.

A rule adequate to address that question must define what each site or channel stores, how an arriving pulse changes that state, and what happens when several pulses arrive. For the proposed circulation, drawing a closed route establishes that the geometry permits a loop. Demonstrating persistence requires the update rule to carry an excitation around that loop and reproduce the circulating state. Relating the resulting state to mass requires a further observable, such as its calculated response to an imposed transfer of momentum.

## What can be checked now

The shell coordinates, channel counts, transfer moments, and recursive volumes can be checked by exact enumeration. For example, assigning one third of a pulse to each radial class preserves total transfer, zero mean displacement, and agreement of the axial second moments with one another. It nevertheless gives an axial second moment of $2/3$, whereas equal transfer to each channel gives $9/13$. The difference, $1/39$, exposes an allocation error that a symmetry check alone would miss.

A physical test of equal transfer requires an independently identified cell, a measured source quantity, and direction-resolved destination readings for the same event. A claim about a physical constant additionally requires a defined observable and a calculation whose choices are fixed before comparison with its measured value.

## Technical documents

- [Cell axioms and the equal-channel postulate](./01_theory_core/AXIOMS_AND_POSTULATES.md)
- [Transfer symmetry and directional moments](./01_theory_core/derivations/SHELL_TRANSFER_SYMMETRY.md)
- [Recursive shell dimension](./01_theory_core/derivations/RECURSIVE_SHELL_DIMENSION.md)
- [Reconstruction of radial transfer shares](./01_theory_core/derivations/RADIAL_CLASS_RECONSTRUCTION.md)
- [Path lengths, delays, and return](./01_theory_core/derivations/PATH_LENGTHS_AND_RECURRENCE.md)
- [Ternary period and the proposed cell cycle](./01_theory_core/derivations/TERNARY_PERIOD_AND_CELL_CYCLE.md)
- [Verification protocols](./03_verification_and_falsification/VERIFICATION_PROTOCOLS.md) and [discrepancy analysis](./03_verification_and_falsification/DISCREPANCY_ANALYSIS.md)
