# What can a calibration predict?

[Hierarchical search theorem](hierarchical-search.md) · [Fixed-bank comparisons](layout-and-resources.md) · [Science guide](README.md)

Suppose a device reports the sizes of all the cells it measured on every call. The report can still miss a factor of order $`N^{1/4}`$ in the optimal number of queries. This is the largest possible gap for the independent tree cuts studied here. Pairwise interference gives a more informative calibration.

## Two instruments with the same cell sizes

Take $`m=2^k`$ with $`k\ge1`$ and $`N=m^4`$. Use a complete binary tree down to $`m`$ blocks of $`m^3`$ addresses. Within each block put $`m`$ fine cells of size $`m^2`$. Individual addresses are the leaves.

On every call **choose a block independently of the mark**. Follow the path to it and include the sibling of each visited nonroot node as an intact cell. Within the chosen block, measure its $`m`$ fine cells. The cut therefore always contains

```math
N/2,\ N/4,\ \ldots,\ m^3
\quad\text{and}\quad m\text{ cells of size }m^2.
```

For instance, with 256 addresses the sizes are 128, 64, 16, 16, 16 and 16. We compare two known laws for choosing the block.

| Block choice | What survives | Optimal query order |
| --- | --- | --- |
| Always the same known block | All the measured cells stay fixed. Search each separately. | $`\Theta_\epsilon(\sqrt N)`$ |
| A fresh uniform block every call | Every block is at risk of a split. Search each fine cell separately. | $`\Theta_\epsilon(N^{3/4})`$ |

For the fixed cut the sum of the [address costs](hierarchical-search.md#model-and-cost-law) equals the sum of the square roots of the cell sizes. The sibling cells contribute a geometric series of order $`\sqrt N`$ and the fine cells contribute $`m\sqrt{m^2}=\sqrt N`$.

For the fresh choice, the split probability at any binary node down to and including a block is the fraction of blocks below it. This is at least $`1/m`$. A fine cell is never split and has inverse square root of size $`1/m`$. Every address therefore has $`t_i=1/m`$ and the sum is $`m^3`$. The adaptive converse holds even when the controller sees the chosen block and the occupied cell after every call. For the direct algorithm, there are $`m^2`$ protected fine cells, each searchable in $`O_\epsilon(m)`$ calls including verification.

All these sets are binary prefixes. The [prefix circuit](layout-and-resources.md#known-controls-and-workspace) uses $`O(\log N)`$ known gates per query and $`O(\log N)`$ qubits including scratch, apart from the supplied oracle. Both experiments have the [linear classical query cost](layout-and-resources.md#classical-queries-in-the-same-model). Indeed, coupling the same cuts to the same classical randomness makes the empty and marked transcripts agree until the mark is queried.

Every realized cut has the same ranks in the two experiments. In particular, the entanglement fidelity with the record discarded, $`\sum_{B\in\mathcal C}d_B^2/N^2`$, agrees for each cut. It also agrees after averaging the channel, as does the [average gate fidelity](layout-and-resources.md#same-gate-fidelity-different-query-exponents). The channels differ in **which** pairs of addresses remain coherent.

## Why the gap is maximal

Let $`B_i`$ be the cell containing address $`i`$ in a random cut, whether or not the device actually receives that address. Define

```math
Y_i=d_{B_i}^{-1/2},\qquad
H=\mathbb E\sum_{B\in\mathcal C}\sqrt{d_B}
  =\sum_i\mathbb E Y_i .
```

The complete distribution of the sizes seen by a **particular** address determines its cost via

```math
t_i=\sup\{r\in[0,1]:\Pr(Y_i\ge r)\ge r\}.
```

To see this, take the finest $`t_i`$ probability mass [used in the converse](hierarchical-search.md#which-histories-to-attenuate). Every such cell has $`Y_i\ge t_i`$. Conversely, a minimizing node has split probability at most $`t_i`$ and size at least $`1/t_i^2`$. Unless it splits, $`Y_i\le t_i`$. For $`r\gt t_i`$ the required tail probability is therefore too small.

These same two observations give $`t_i^2\le\mathbb E Y_i\le2t_i`$, since $`Y_i\le1`$. Summation and Cauchy–Schwarz give

```math
\frac H2\le\sum_i t_i\le\sqrt{NH},\qquad H\ge\sqrt N.
```

The last inequality holds on every cut by squaring the sum of square roots. Two devices with the same $`N`$ and even just the same $`H`$ have a ratio of optimal query counts at most $`O_\epsilon(\sqrt{N/H})=O_\epsilon(N^{1/4})`$. The example above attains that order while matching the entire multiset on every call. It changes the distribution at a specified address.

## Calibration with two addresses

For distinct $`i,j`$ let $`\delta_{ij}`$ be the probability that a cut separates them. Put $`\delta_{ii}=0`$. A hidden measurement multiplies the off-diagonal address matrix element by $`1-\delta_{ij}`$. This gives an experiment that does not need a known predicate.

1. Prepare $`(|i\rangle+|j\rangle)/\sqrt2`$ and the bit response $`|+\rangle`$. The XOR leaves this input unchanged for any mark.
2. Make one charged call and discard any records.
3. Measure the address in the symmetric and antisymmetric basis of this pair. The antisymmetric outcome has probability $`\delta_{ij}/2`$, since a separating cut leaves an equal incoherent mixture.

In the common tree, $`\delta_{ij}`$ is the split probability of the lowest common ancestor of the pair. In row $`i`$ of the deficit table let $`\delta_{i,(s)}`$ be the $`s`$th smallest entry, including the diagonal. Then

```math
t_i=\min_{1\le s\le N}
 \max\{\delta_{i,(s)},s^{-1/2}\}.
```

Indeed all leaves in a node $`B\ni i`$ have deficit at most $`q_B`$ from $`i`$. Taking $`s=d_B`$ gives one direction. Conversely, the largest ancestor of $`i`$ with split probability at most $`\delta_{i,(s)}`$ contains at least the first $`s`$ leaves in that order. Its size gives the other direction, including ties.

An entrywise error at most $`\eta`$ changes each sorted value, and hence each $`t_i`$, by at most $`\eta`$. The error in the sum is at most $`N\eta`$. For $`N\ge2`$ and $`0\lt\alpha\lt1`$, one sufficient number of independent trials **per unordered pair** is

```math
L=\left\lceil\frac{2}{\eta^2}
       \log\frac{N(N-1)}{\alpha}\right\rceil
\qquad(\eta\gt0).
```

Here $`\log`$ is natural. Twice the sample frequency of the antisymmetric outcome estimates the deficit. [Hoeffding's bound](https://doi.org/10.1080/01621459.1963.10500830) gives failure probability at most $`2\exp(-L\eta^2/2)`$ per pair, so all estimates meet the tolerance with probability at least $`1-\alpha`$. This direct calibration costs $`L\binom N2`$ calls, potentially more than a classical scan. It predicts the sum in an order bound. The search theorem assumes a known layout and law and gives no guarantee for implementing the schedule from noisy estimates.

## Where the tree matters

For hidden records, the deficit table satisfies the strong triangle inequality $`\delta_{ij}\le\max(\delta_{ih},\delta_{hj})`$ because the two ancestor nodes meeting at $`h`$ are nested. Conversely any symmetric table in $`[0,1]`$ with zero diagonal and this inequality defines an equivalent hidden measurement. Draw a uniform threshold in $`[0,1]`$ and group two leaves together when their deficit is at most the threshold. The inequality makes this an equivalence relation, and the partitions are nested as the threshold varies. Add individual leaves if some distances vanish. The probability of separating each pair is exactly its deficit. This realizes the same hidden channel when the noise acts entrywise by these real coherence factors and the calls are independent. It says nothing about the information in a different instrument's records.

Two examples show why the physical cells need care when cuts cross.

- **A fresh balanced split.** For even $`N`$, choose uniformly among all partitions into two equal halves. Every address always sees a cell of size $`N/2`$. Applying the tail formula to these physical cells would predict order $`\sqrt N`$. In fact a second address is in the other half with probability $`N/[2(N-1)]`$. The hidden channel is precisely full address dephasing at this rate, so [the singleton law](model.md#three-limits) gives order $`N`$. The pair table correctly describes the hidden channel.
- **Rows or columns.** On an $`m\times m\times m`$ array, measure either the first coordinate or the second with equal probability. Each advertised row or column has split probability $`1/2`$ for $`m\ge2`$. Minimizing over just these cells, the root and leaves would give order $`m^3`$. But fixing both coordinates gives $`m^2`$ protected intersections of size $`m`$, searchable in $`O_\epsilon(m^{5/2})`$ calls. Here three addresses forming a right angle in the first two coordinates can have deficits $`1/2,1/2,1`$, outside the tree condition.

[Query law and proof](hierarchical-search.md) · [Finite checks](../verification/README.md) · [Related work](../references/RELATED_WORK.md)
