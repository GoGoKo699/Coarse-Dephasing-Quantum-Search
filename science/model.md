# Oracle model and optimal query count

This page treats one fixed partition. [Independent cuts of an address tree](hierarchical-search.md) allow different resolutions on successive calls. [Renewal bank measurements](renewal-bank-search.md) keep the partition fixed and change the event clock.

The input is a bit string $`x\in\{0,1\}^N`$ of Hamming weight at most one. The output is the unique marked address, or `none` for the all-zero string. A given partition $`B_1,\ldots,B_K`$ of the $`N`$ active basis addresses has nonempty sizes $`d_b=|B_b|`$. The partition and probability $`p\in[0,1]`$ are known.

One call first applies the XOR oracle

```math
U_x|i,z\rangle=|i,z\oplus x_i\rangle.
```

Then, independently on each call, with probability $`p`$ the address is projectively measured with projectors $`P_b=\sum_{i\in B_b}|i\rangle\langle i|\otimes I`$. With probability $`1-p`$ the address is left intact. The response qubit and work registers are untouched by the measurement. Ignoring the record yields the post-oracle channel

```math
\mathcal D_{p,B}(\rho)=(1-p)\rho+p\sum_b P_b\rho P_b.
```

The richest interface reports whether a measurement occurred and, on a measurement, its bank label. These classical data arrive after the call. There is no operation between the XOR and the measurement. The controller can perform arbitrary input-independent quantum operations between calls with arbitrary auxiliary memory. In particular, the controller can use the past records and make adaptive choices. The exposed address register itself is subject to the specified channel each time it is queried.

## Theorem

For every fixed worst-case error $`0\lt\epsilon\lt1/2`$, the minimum worst-case number of charged calls is

```math
Q_\epsilon(N,p,B)=\Theta_\epsilon\left(\sqrt N+
    \sum_{b=1}^{K}\min\{p\,d_b,\sqrt{d_b}\}\right).
```

The constants are uniform in the partition, $`N`$, and $`p`$. The [algorithm](upper-bound.md) uses no measurement record. The [converse](lower-bound.md) allows the full classical record, so the same order holds whether the flag, bank label, both, or neither are exposed. Each physical oracle invocation counts, including verification and any padding. The [resource account](layout-and-resources.md) gives the classical comparison and the known-gate costs for structured encodings.

## Three limits

| Address layout | Optimal calls at fixed error |
| --- | --- |
| A single bank | $`\Theta(\sqrt N)`$ for every $`p`$ |
| Singleton banks | $`\Theta(\sqrt N+pN)`$ |
| $`K`$ equal banks of size $`d=N/K`$ | $`\Theta(\sqrt N+\min\{pN,K\sqrt d\})`$ |

At $`p=1`$, a definite bank still supports arbitrary coherent queries inside that bank. At $`p=0`$ the oracle is ideal. The phase used in Grover iterations comes from keeping the response in $`|-\rangle`$. Exact candidate verification uses the bit answer on a basis query, which is available in this model even when $`p=1`$.

[Science guide](README.md) · [Search algorithm](upper-bound.md) · [Adaptive lower bound](lower-bound.md)
