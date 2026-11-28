# Kretov Matrix — Lexicon

[Project overview](../README.md) · [Axioms and postulates](../01_theory_core/AXIOMS_AND_POSTULATES.md)

The notation **0–26–27** names the center, the shell count, and the total site count of one cell. These entries answer different questions: where the origin is, how many sites surround it, and how many sites belong to the whole cell.

| Term and symbol | Definition in the model | Mathematical expression | Mathematical or physical counterpart | Unit or scale |
|---|---|---|---|---|
| **Ternary coordinate alphabet** $T$ | The three allowed offsets along one axis relative to the chosen center. | $T=\{-1,0,+1\}$ | Balanced ternary digits used as local coordinates | Dimensionless |
| **Cell** $C_p$ | All sites whose three coordinate offsets from the lattice site $p$ belong to $T$. | $C_p=p+T^3$ | Cubic lattice neighborhood, including its center | 27 sites |
| **Active center** $p$ | The site about which a cell is defined and from which the manuscript proposes outward transfer. Its local coordinate is zero in all three axes. | $p-p=(0,0,0)$ | Local origin; proposed source of a transfer | One site; transfer quantity unspecified |
| **Shell** $S_p$ | All sites of the cell other than its center. | $S_p=C_p\setminus\{p\}$ | The 26 neighbors in a three-dimensional Moore neighborhood | 26 sites |
| **Radial class** | Shell sites at the same Euclidean distance from the center. The classes contain 6 face centers, 12 edge midpoints, and 8 vertices. | For $v=(x,y,z)\in T^3$, the class index is $k=x^2+y^2+z^2\in\{1,2,3\}$ on the shell. | Three distance classes of the cubic lattice | $k$ is dimensionless; distance is $\sqrt{k}$ axial steps |
| **Opposite pair** | Two shell sites exchanged by inversion about $p$. Each pair defines one line through the center. | $\{p+v,p-v\}$ for a nonzero offset $v$ | Pair under central inversion | 13 pairs per cell |
| **Outward channel** | One directed transfer from the center toward a specified shell site. The opposite direction from the center is a separate outward channel. | $p\to p+v$, with $v\in T^3\setminus\{(0,0,0)\}$ | Directed connection between two sites | 26 outgoing channels per center |
| **Center-to-shell count ratio** $R$ | Number of central sites divided by the number of shell sites in one cell. | $R=1/26$ | Ratio of two counts | Dimensionless |
| **Channel share** | Fraction of a unit outward transfer assigned to one channel. The equal-channel postulate fixes this fraction. | $1/26$ per channel; the 26 shares sum to $1$ | Normalized share of a transferred quantity | Dimensionless |
| **Whole-cell-to-shell ratio** | Total number of sites in the cell divided by the shell count. The manuscript also associates this ratio with cell pulsation. | $27/26=1+R$ | Ratio of two counts; a physical pulsation would require a specified varying quantity | Dimensionless |
| **Ternary period** `001` | Shortest repeating block in the ordinary base-three fractional expansion of $R$. | $R=(0.\overline{001})_3$ | Period of a positional numeral | 3 digit positions |
| **Tick** | One application of a local evolution rule. The manuscript proposes measuring elapsed time by counting ticks. | A sequence of states can be indexed by $n=0,1,2,\ldots$; the update rule remains open. | Discrete update index | Ticks; duration in seconds unspecified |
| **Pulse** | A proposed transfer of excitation between sites. The geometry specifies possible destinations. | No state variable, amplitude law, or propagation time has yet been fixed by the axioms. | Propagating excitation | Physical unit unspecified |
| **Circulating excitation** | A proposed persistent circulation within the lattice, associated in the manuscript with mass. | A closed route is geometrically definable; persistence requires a solution of the evolution law. | Candidate localized dynamical state | A mass in kilograms requires a defined observable and scale |

## Conventions for calculations

**Center and internal state.** The coordinate $(0,0,0)$ identifies a position relative to a chosen center. It assigns no numerical value to energy, amplitude, or stored excitation at that site. A site can be the center of its own cell and a shell site of another cell.

**Direction and length.** A channel is identified by its displacement $v$. Its length in axial steps is $\sqrt{x^2+y^2+z^2}$. Counting all 26 displacements gives 26 channels. Grouping opposite displacements gives 13 lines. Grouping by length gives three radial classes. Each count refers to a different property of the same shell.

**Length and delay.** The ratio $1:\sqrt{2}:\sqrt{3}$ compares path lengths. The same ratio would compare transmission times if a common propagation speed along those paths were established. Until the theory specifies how transfer occurs, the geometric calculation determines lengths alone.

**Count ratio and transfer law.** The count ratio $R=1/26$ follows from the cell definition. Assigning that fraction to every outward channel uses the equal-channel postulate. This distinction matters whenever a calculation moves from counting possible destinations to predicting how much reaches each one.

**Digit and tick.** The numeral $0.\overline{001}_3$ uses ordinary base-three place values. The coordinates use the signed alphabet $\{-1,0,+1\}$. Both constructions use powers of three. Interpreting the digit period as a physical cycle of accumulation and release requires a rule relating digit positions to successive cell states.
