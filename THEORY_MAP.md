# Kretov Matrix — Theory Map

[Project overview](./README.md) · [Executive summary](./EXECUTIVE_SUMMARY.md) · [Axioms and postulates](./01_theory_core/AXIOMS_AND_POSTULATES.md)

The physical proposal is that the same local cell can transmit an excitation, sustain its circulation, and alter the transmission of nearby excitations. The project has a precise geometry, an outward-transfer postulate, and a candidate rule for an already circulating state. The central problem is to determine how a cell selects its response from its physical state and incoming signals.

## What follows from which premise

| Starting point | Established consequence | Open physical question |
|---|---|---|
| Three coordinates with offsets $-1,0,+1$ and the Euclidean metric of a cube | One center, 26 shell sites, 13 opposite pairs, and three distances in the ratio $1:\sqrt{2}:\sqrt{3}$. | What observable identifies a cell and its orientation independently of these counts? |
| Equal division of a unit outward transfer | Each channel receives $1/26$. The face, edge, and vertex classes receive $3/13$, $6/13$, and $4/13$. | Which source preparations produce equal division? How does the response change when a pulse arrives from a known direction? |
| Straight links, a common speed, and immediate onward transfer | Elapsed time determines the counts of the three link lengths for a finite path when the launch time and scale are known. | Which propagation and waiting-time law does the cell actually obey? |
| Two preceding edge-class displacements forming an equilateral turn, followed by the closing rule | The pulse returns after three transfers with its incoming history restored. The signed triangle normal is conserved. | How is the history stored? What interaction selects closure, and what happens after a perturbation? |
| Repeated subdivision retaining the 26 shell children at each scale | The limiting retained set has box-counting dimension $\ln(26)/\ln(3)$. | Which physical quantity occupies that support, and across what scale range? |
| Positional base-three expansion of the center-to-shell count ratio | $1/26=(0.\overline{001})_3$, with remainder cycle $1\to3\to9\to1$. | Which stored quantity would distinguish two accumulation stages and produce a release on the third? |

## Where the results meet

**Count and transfer.** The ratio $1/26$ follows from counting one center and 26 shell sites. Assigning that fraction to each channel requires equal division. Cubic symmetry alone permits different shares for face, edge, and vertex channels. This distinction gives the project an experimental question: does a specified physical preparation populate the three classes in the predicted proportions? [Inverse test using three returns](./03_verification_and_falsification/THREE_RETURN_WEIGHT_TEST.md)

**Propagation and circulation.** Under repeated equal division, the fraction of a tracked pulse following one specified triangle for a full circuit is $(1/26)^3$. Under deterministic closure using the previous two displacements, that fraction is one. Both calculations use the same lattice. Applied to the same incoming preparation, they predict different outcomes. A unified law must identify the state difference that selects the response before the outgoing direction is observed. [Triangle retention](./01_theory_core/derivations/TRIANGLE_CIRCULATION_GAIN.md) · [Two-link closure](./01_theory_core/derivations/TWO_LINK_MEMORY_AND_TRIANGLE_CLOSURE.md)

**Arithmetic period and physical period.** In ternary division, one update emits one digit. On the triangular orbit, one update moves the pulse to another vertex. A physical connection between these periods requires an observable that can be recorded on each orbit update. For the proposed accumulation-and-release interpretation, that record must identify what accumulates, when it leaves, and how the cell returns to its initial state. [Ternary period and cell cycle](./01_theory_core/derivations/TERNARY_PERIOD_AND_CELL_CYCLE.md)

**Local order and global history.** A vortex can repeat locally while the rest of the lattice changes. If the full update is injective, two distinct complete states cannot acquire the same complete successor. A proposed collision that forms a recurring local vortex must then preserve the distinction between incoming histories somewhere in the full state. Tracking the surroundings is essential to a claim about formation or irreversibility. [Capture and reversibility](./01_theory_core/derivations/CAPTURE_AND_REVERSIBILITY.md)

## The next decisive calculation

Specify one local update in terms of quantities available at a site before transfer. Its inputs must identify the stored state and the arrivals. Its outputs must determine the new stored state and the quantity sent along each participating channel. The same update must be used in three preparations:

1. **Outward launch.** Prepare the central source and calculate the 26 outgoing shares. Compare the resulting class totals and directional moments with the equal-transfer benchmark.
2. **Prepared circulation.** Supply the two-link history of an equilateral turn and calculate the next three transfers. Record route retention, signed orientation, and the state left at each visited site.
3. **Formation.** Start with incoming pulses outside the prepared orbit. Calculate whether any collision produces persistent local circulation. Track the outgoing quantity and the environmental record through subsequent circuits.

The third preparation distinguishes a mechanism that forms a vortex from a rule that can maintain one after its history has been supplied. If an additional state variable is needed, its definition must explain how the initial preparation sets it, which update changes it, and which observation could distinguish its possible values.

## Scope of the physical claims

The current derivations support exact checks of lattice geometry and conditional transfer rules. Light, inertial mass, gravity, and an arrow of time remain physical interpretations at different stages of specification. A propagating pulse needs a derived propagation law. A mass assignment needs a measurable inertial response of the circulating state. The proposed gravitational mechanism needs a calculation of how one excitation changes another's trajectory. An arrow of time needs a statement about recovery of the full state or a precisely defined loss of information in the observed variables.

Historical, philosophical, and cross-domain parallels can motivate questions about the center, the shell, and recurrence. Their evidential value depends on a specified correspondence that yields a test beyond the shared number or image. The strongest present result is the ability to say exactly which observations distinguish several mechanisms built on the same ternary geometry.
