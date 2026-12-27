# Science guide

## Changing resolution

[Search with changing measurement resolution](hierarchical-search.md) defines independent cuts of an address tree. It proves the query law by grouping addresses at different scales and bounding the progress of an arbitrary adaptive strategy.

[What can a calibration predict?](calibration.md) gives the largest possible cost gap at identical cell sizes, a two-address experiment and two failures with crossing partitions. The [finite checks](../verification/README.md) compare the theorem with explicit measurements.

## Fixed banks

[Oracle model and theorem](model.md) defines the bit oracle, the measured address partition, and the regime of the optimal query law.

[Search algorithm](upper-bound.md) gives a fixed-budget circuit schedule based on two kinds of Grover trials and exact bit verification. [Adaptive lower bound](lower-bound.md) proves the matching order for controllers that can use every post-query noise record and keep arbitrary coherent memory.

[Layout examples and resource accounting](layout-and-resources.md) gives the matched-fidelity separation and connects the query guarantee to address preparation and diffusion gates. [Related work](../references/RELATED_WORK.md) compares full address dephasing, the earlier two-bank model, and depth-limited search.

[Stationary renewal bank measurements](renewal-bank-search.md) gives the matching adaptive query bound for a heterogeneous partition and the optimal pooling threshold for arbitrary known bank sizes with this clock. The lower bound conditions on the exogenous clock and retains all bank outcomes for adaptive feedback. [Quantum-Search-Noise-Clocks](https://github.com/GoGoKo699/Quantum-Search-Noise-Clocks/blob/main/science/renewal-bank-search.md)
