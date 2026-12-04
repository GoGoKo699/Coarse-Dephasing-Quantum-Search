# Search algorithm

For $`p\gt0`$, pool the addresses in all banks with $`d_b\le p^{-2}`$. Search each remaining bank on its own. For $`p=0`$, use the whole address set as one pool. Within a search set $`S`$ of size $`m`$, the Grover step calls the bit oracle with its target in $`|-\rangle`$ and applies a known reflection about

```math
|s_S\rangle=\frac{1}{\sqrt m}\sum_{i\in S}|i\rangle.
```

Repeat trials from a fresh $`|s_S\rangle`$. Measure the resulting address. Initialize the target in $`|0\rangle`$, query that definite address, and accept it if the returned bit is one. The last call is an exact classical certificate. The bank measurement leaves this basis verification and its bit intact. An empty input never produces an accepted candidate.

## Short trials on the pool

Let $`m`$ be the number of pooled addresses. An empty pool is skipped, and a one-element pool is verified directly. For $`m\ge2`$ and $`0\le p\le1/2`$, choose

```math
r=\left\lfloor\frac18\min\{\sqrt m,1/p\}\right\rfloor,
\qquad \theta=\arcsin(1/\sqrt m),
```

with $`1/p=\infty`$ at $`p=0`$. A run uses $`r`$ Grover iterations and one verification call. Conditioned on no bank measurement in the Grover portion, a mark in the pool is returned with probability $`\sin^2((2r+1)\theta)`$. Since $`2r+1\le\sqrt m`$ and $`\theta\le\pi/(2\sqrt m)`$, the angle is at most $`\pi/2`$. Also $`(1-p)^r\ge e^{-2pr}\ge e^{-1/4}`$. The unconditional probability of certified success is bounded below by

```math
(1-p)^r\sin^2((2r+1)\theta)
  \ \ge\ \frac{4e^{-1/4}}{\pi^2}\frac{(r+1)^2}{m}.
```

Any successful noisy trajectory increases this probability. No decision uses the records. Taking $`\left\lceil(\pi^2 e^{1/4}/4)\,m\log(1/\epsilon)/(r+1)^2\right\rceil`$ independent trials gives failure probability at most $`\epsilon`$ when the pool contains the mark. This costs $`O_\epsilon(\sqrt m+pm)`$ calls. For $`p\gt1/2`$ scan the pool with at most $`m\le2pm`$ basis queries.

## Coherent trials in each large bank

When the search set is a single bank, every state during its Grover evolution is in that bank. The channel acts as the identity on that state, so perform ordinary Grover search.

For $`d_b\ge2`$, put $`\theta_b=\arcsin(1/\sqrt{d_b})`$ and take the nonnegative integer $`r_b`$ nearest to $`\pi/(4\theta_b)-1/2`$. When the bank contains the mark, one trial succeeds with probability at least $`\cos^2\theta_b\ge1/2`$. Use $`\lceil\log_2(1/\epsilon)\rceil`$ verified trials. Resolve a singleton, if handled individually, by one basis query.

## Budget

The procedure can return as soon as it verifies a candidate. Otherwise it completes its fixed schedule and returns `none`. Only the unique search set containing the mark can cause a missed identification. No unmarked set can return a false candidate. The query budget therefore needs no error allocation that scales with the number of banks.

```math
O_\epsilon\left(\sqrt m+pm+\sum_{b:\,d_b\gt p^{-2}}\sqrt{d_b}\right)
 = O_\epsilon\left(\sqrt N+\sum_b\min\{p d_b,\sqrt{d_b}\}\right).
```

The encoding of the known subsets controls the cost of preparing $`|s_S\rangle`$ and realizing its reflection. See the [gate and workspace account](layout-and-resources.md).

[Oracle model](model.md) · [Adaptive lower bound](lower-bound.md)
