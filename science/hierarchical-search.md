# Search with changing measurement resolution

[Science guide](README.md) · [Fixed banks](model.md) · [Calibration and optimal separation](calibration.md)

A measurement can read different lengths of an address prefix on the same call. For example, it might distinguish one half of the memory as a single bank and resolve the other half into individual addresses. On the next call it might exchange their roles. How do we choose which addresses to search coherently?

## Model and cost law

Keep the [zero-or-one-mark task](model.md) on $`N`$ addresses. Each charged call applies the supplied XOR oracle, then immediately measures the address. Between calls the controller can use arbitrary input-independent operations, protected memory and all earlier classical outcomes.

The known banks are nodes of a finite rooted tree with the addresses as leaves. Identify each node with its set of leaves, merging duplicates. Two nodes are disjoint or one contains the other. A **cut** is any partition into nodes. Draw a fresh cut $`\mathcal C`$ independently on each call from a fixed known law. Measure the projectors onto its cells, leaving response and workspace untouched. Choices in different branches of the tree may be correlated within a cut. A cut consisting of the root alone leaves the address undisturbed.

The richest interface returns the whole cut and the occupied cell as classical data after the call. There is no advance warning, coherent access to the measurement environment or operation between XOR and measurement. At the other extreme all records can be hidden.

For a node $`B`$, write

```math
d_B=|B|,\qquad p_B=\Pr(B\in\mathcal C),\qquad
q_B=1-\sum_{C\supseteq B}p_C .
```

The marginal probability of including a cell in the cut is independent of the queried state. The probability of observing that cell also depends on the state. The ancestors in the sum include $`B`$ itself. At most one appears on any cut. Thus $`q_B`$ is the probability that the measurement splits $`B`$ into smaller cells. This probability can only decrease on descent toward a leaf.

**Theorem.** For each address $`i`$ define its cost per address $`t_i`$ by

```math
t_i=\min_{B\ni i}\max\left\{q_B,\frac{1}{\sqrt{d_B}}\right\}.
```

For every fixed worst-case error $`0\lt\epsilon\lt1/2`$, the optimal worst-case number of calls satisfies

```math
Q_\epsilon=\Theta_\epsilon\left(\sum_{i=1}^N t_i\right).
```

The constants are uniform in the tree, its depth and the cut distribution. The upper bound uses no records. The converse allows the richest interface. Every call counts, including a basis query to verify a sampled address. The theorem prices queries with the tree and law supplied. Learning those data and synthesizing arbitrary state preparations are separate costs.

The two terms in the maximum have a simple interpretation. A coherent search of a set of size $`d`$ costs order $`\sqrt d`$, hence $`1/\sqrt d`$ per address. If the measurement might split the set, short runs with restarts have an additional cost of order the split probability per address. A different set can minimize this balance at each address. The proof must turn these overlapping choices into one affordable search schedule.

For a fixed partition measured with probability $`p`$, use either the root cut or that partition. In a bank of size $`d_b`$ the score reduces to

```math
t_i=\max\{N^{-1/2},\min(p,d_b^{-1/2})\}.
```

Summing recovers the [fixed-bank order](model.md) within a factor of two in its cost expression. The result also covers a single address, with $`t_1=1`$. The [renewal model](renewal-bank-search.md) treats a different change in the experiment, where the next event can depend on previous event times.

## Search schedule

For each $`a=1,1/2,1/4,\ldots`$ with a nonempty bin, consider the addresses with $`a\le t_i\lt 2a`$. Take the maximal nodes $`R`$ with $`q_R\lt2a`$. They partition the leaves since every leaf has zero split probability. In each such node search the subset $`S`$ of addresses in this bin. Skip empty subsets. Each address appears in precisely one search.

Let $`m=|S|`$. Prepare the uniform state on $`S`$, apply a short Grover run, measure a candidate and verify it with an XOR query on that basis address. If the sampled cut does not split $`R`$, its cell containing $`R`$ is certain and the search state is preserved. Thus a run of $`r`$ iterations has a clean component of probability at least $`(1-q_R)^r`$. The algorithm never has to tell when this happened.

For $`m\ge2`$ and $`q_R\le1/2`$ use

```math
r=\left\lfloor\frac18\min\{\sqrt m,1/q_R\}\right\rfloor,
```

taking the reciprocal of zero as infinity. The [short-trial estimate](upper-bound.md#short-trials-on-the-pool) uses only the clean component. When the mark is in $`S`$, the certified success probability is at least $`4e^{-1/4}(r+1)^2/(\pi^2 m)`$. Fresh restarts with that estimate give error at most $`\epsilon`$ in $`O_\epsilon(\sqrt m+q_R m)`$ calls. For $`m=1`$ or $`q_R\gt1/2`$, a basis scan obeys the same budget. Return the first verified address, or `none` when the schedule ends. Only the group containing the mark can err.

### Why small groups do not cost a factor of the depth

The linear costs $`2am`$ sum to at most $`2\sum_i t_i`$. When $`m\ge1/a^2`$, charge $`\sqrt m\le am`$ to the members of $`S`$. For smaller groups, $`\sqrt m\lt 1/a`$. To pay this overhead, distribute $`1/a`$ equally among **all** leaves of $`R`$, including the ones outside the bin. This is accounting only.

A member of $`S`$ has a minimizing node inside $`R`$ with size greater than $`1/(4a^2)`$, since both terms in the maximum are below $`2a`$. Hence $`1/\sqrt{d_R}\lt2a`$. Every leaf $`j\in R`$ has $`t_j\ge1/\sqrt{d_R}`$. Its candidate nodes inside $`R`$ are no larger than $`R`$, and every strict ancestor of $`R`$ has split probability at least $`2a`$. The charge to $`j`$ at this scale is therefore at most

```math
\frac{1}{a d_R}\le\min\{4a,t_j^2/a\}.
```

There is at most one charge at each scale. Sum $`4a`$ for $`a\lt t_j/2`$ and $`t_j^2/a`$ for $`a\ge t_j/2`$. Each geometric sum is at most $`4t_j`$. The total cost has the claimed order even for a highly unbalanced tree.

## Adaptive converse

Fix a strategy with a cap of $`T`$ calls. Pad early exits with discarded basis calls while protecting the output. As in the [fixed-bank proof](lower-bound.md), purify the controls and retain inaccessible orthogonal copies of every cut and outcome. The controller can still use its own classical records.

### Which histories to attenuate

For each hypothetical mark $`i`$, take probability mass $`t_i`$ from the finest cells containing $`i`$ first, taking part of the last cell's mass if necessary. In formulas, set $`\lambda_{iB}=0`$ if $`i\notin B`$ or $`p_B=0`$, and otherwise put

```math
p_B\lambda_{iB}=\min\{p_B,(t_i-q_B)_+\},\qquad
\sum_{B\ni i}p_B\lambda_{iB}=t_i .
```

Here $`x_+=\max(x,0)`$. The sum follows because along the path from leaf to root the intervals $`[q_B,q_B+p_B]`$ fill $`[0,1]`$ with disjoint interiors. Each weight is the length of the overlap with $`[0,t_i]`$.

**Local equality.** If $`\lambda_{iB}\gt0`$, every $`j\in B`$ has $`t_j=t_i`$ and $`\lambda_{jB}=\lambda_{iB}`$. Indeed $`q_B\lt t_i`$ forces $`1/\sqrt{d_B}\ge t_i`$. All strict descendants have even larger inverse square root of size. A minimizer for $`i`$ must therefore be $`B`$ or one of its ancestors. These nodes are shared by every leaf in $`B`$, and no descendant can improve their value for any such leaf.

Write $`A`$ for the unit null-input purification. For input marked at $`i`$, let $`\Phi_i`$ denote its purification with each newly recorded outcome $`B`$ attenuated in amplitude by $`1-\lambda_{iB}`$ on the inaccessible copy. Tracing out that copy removes cross terms between different records. The resulting subnormalized state is bounded above by the true marked state in positive semidefinite order, since each history contributes its original positive state multiplied by a factor in $`[0,1]`$.

Use $`H_i=\lVert A-\Phi_i\rVert^2`$. Initially every $`H_i`$ vanishes. At the end, projection onto the answer `none` gives null norm at least $`\sqrt{1-\epsilon}`$ and attenuated marked norm at most $`\sqrt\epsilon`$, so

```math
H_i(T)\ge(\sqrt{1-\epsilon}-\sqrt\epsilon)^2 .
```

### One call in an address sector

Resolve the address into $`j`$ and the response into the two eigenstates of the bit flip. The marked XOR contributes a sign $`s=-1`$ only when $`j=i`$ and the response is minus. Otherwise $`s=1`$. Let $`a,z`$ be the corresponding vector components of $`A,\Phi_i`$, including all earlier history and workspace. On a fresh cut let $`B_j`$ be the cell containing $`j`$ and put

```math
D=\lambda_{iB_j},\quad u_{ij}=\mathbb E D,\quad
v_{ij}=\mathbb E(2D-D^2)\ge u_{ij}.
```

The new record separates different cuts and outcomes orthogonally. Distinct address and response sectors also stay orthogonal through this call. The exact contribution to the change of $`H_i`$ is therefore

```math
\begin{aligned}
&\mathbb E\lVert a-s(1-D)z\rVert^2-\lVert a-z\rVert^2\\
&=-v_{ij}\lVert z\rVert^2+
 2[1-s(1-u_{ij})]\,\mathrm{Re}\langle a,z\rangle .
\end{aligned}
```

For $`s=1`$, completing the square bounds this by $`u_{ij}\lVert a\rVert^2`$, including the zero case. For $`s=-1`$, use $`u_{ii}=t_i`$ and $`(2-t_i)^2\le4`$ to bound it by $`4\lVert a\rVert^2/t_i`$.

Weight the progress for mark $`i`$ by $`t_i`$. Local equality guarantees that a cell with any positive attenuation contributes the same weight for every leaf it contains and satisfies $`d_B t_j^2\le1`$. Hence

```math
\begin{aligned}
\sum_i t_i u_{ij}
 &=\sum_{B\ni j}p_B\sum_{i\in B}t_i\lambda_{iB}\\
 &\le\sum_{B\ni j}p_B\lambda_{jB}/t_j=1 .
\end{aligned}
```

All positive-sign terms together cost at most $`\lVert a\rVert^2`$. The single possible negative-sign term adds at most $`4\lVert a\rVert^2`$. Summing over sectors gives weighted progress at most five per call. Common interquery isometries preserve the distances. Combining with the terminal bound gives

```math
T\ge \frac{(\sqrt{1-\epsilon}-\sqrt\epsilon)^2}{5}
       \sum_i t_i .
```

The proof uses independence between calls and the common tree. [Calibration and separation](calibration.md) shows what fixed cell sizes can hide, how pairwise interference predicts the cost and where crossing partitions invalidate the argument.

[Science guide](README.md) · [Finite checks](../verification/README.md) · [Related work](../references/RELATED_WORK.md)
