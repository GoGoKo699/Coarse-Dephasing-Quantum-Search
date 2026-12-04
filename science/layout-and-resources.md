# Bank layouts and resources

[Science guide](README.md) · [Model](model.md) · [Algorithm](upper-bound.md) · [Lower bound](lower-bound.md)

## Equal-size banks

If every bank has $`D`$ addresses, there are $`N/D`$ banks and the search law reduces to

```math
Q_\varepsilon=\Theta_\varepsilon
\!\left(\sqrt N+\min\{pN,N/\sqrt D\}\right).
```

The penalty beyond the clean search term grows as $`pN`$ until $`p=D^{-1/2}`$. Above that rate the within-bank searches set the penalty. Singleton banks give full address dephasing and $`Q_\varepsilon=\Theta_\varepsilon(\sqrt N+pN)`$. A single bank gives $`Q_\varepsilon=\Theta_\varepsilon(\sqrt N)`$ for every $`p`$, because that measurement preserves the input state.

## Why pool the small banks

Take $`p=N^{-1/4}`$. Put $`N-K`$ addresses in one bank and give each of the remaining $`K=\lfloor N^{3/4}\rfloor`$ addresses a singleton bank. The short-restart schedule on the entire address set budgets $`\Theta_\varepsilon(\sqrt N+pN)=\Theta_\varepsilon(N^{3/4})`$ calls. The schedule that searches each bank separately budgets $`\Theta_\varepsilon(K+\sqrt{N-K})=\Theta_\varepsilon(N^{3/4})`$ calls.

The partition-adapted algorithm pools the singletons and searches the large bank separately. Its budget is

```math
O_\varepsilon\!\left(\sqrt K+pK+\sqrt{N-K}\right)
=O_\varepsilon(\sqrt N),
```

which meets the [lower bound](lower-bound.md). The two larger budgets are for the specified schedules. The query theorem minimizes over all permitted algorithms.

## Same gate fidelity, different query exponents

Discard the classical records and view the bank measurement as a noise channel on the address alone. Its Kraus operators are $`\sqrt{1-p}\,I_N`$ and $`\sqrt p\,P_b`$, where $`P_b`$ has rank $`d_b`$. Entanglement fidelity at the maximally mixed state and average gate fidelity to the identity are

```math
F_{\mathrm e}=1-p+\frac{p}{N^2}\sum_b d_b^2,
\qquad
F_{\mathrm{avg}}=\frac{N F_{\mathrm e}+1}{N+1}.
```

The first formula follows by evaluating the overlap of each Kraus operator on a normalized maximally entangled pair. The second is the standard average-fidelity identity. The same $`F_{\mathrm e}`$ applies to the noise channel tensored with the identity on the answer bit, with $`2N`$ replacing $`N`$ in the average-fidelity conversion. Thus the example also matches the joint unflagged device's average gate fidelity to the ideal bit oracle. [Nielsen, *A simple formula for the average gate fidelity of a quantum dynamical operation*](https://arxiv.org/abs/quant-ph/0205035).

For each even integer $`m\ge2`$, use either of the following layouts.

| Layout | Shared bank | Other bank sizes |
| --- | --- | --- |
| A | $`3m^2`$ | One of size $`1+m(5m/2-1)`$ and $`m`$ of size $`1+m`$ |
| B | $`3m^2`$ | One of size $`1+3m^2/2`$, one of size $`1+m(2m-1)`$, and $`m-1`$ singletons |

Both layouts have $`m+2`$ banks, $`N=1+13m^2/2`$ addresses, and largest bank $`3m^2`$. To check equality of the square sums, omit the shared bank and write each remaining size as $`1+my`$. The two lists of $`y`$ have equal length and the same sum and sum of squares, by

```math
(5m/2-1)+m=(3m/2)+(2m-1),\qquad
(5m/2-1)^2+m=(3m/2)^2+(2m-1)^2.
```

At a fixed positive $`p`$, every growing bank eventually contributes its square root and each singleton contributes $`p`$. Layout A has $`m`$ growing banks of size $`1+m`$, giving total cost $`\Theta_{p,\varepsilon}(m^{3/2})=\Theta_{p,\varepsilon}(N^{3/4})`$. Layout B has three banks of order $`m^2`$ and $`m-1`$ singletons, giving $`\Theta_{p,\varepsilon}(m)=\Theta_{p,\varepsilon}(\sqrt N)`$. The two devices share the same query interface and fidelity statistics at each $`m`$. Their optimal costs depend on how the bank sizes are distributed.

## Classical queries in the same model

A basis-address query reads the predicate bit exactly. The bank measurement has no effect on the address and any returned bank label is determined by that address. A deterministic scan uses at most $`N`$ calls. For the lower bound, couple the null input with a uniformly random marked address, using the same private randomness and measurement-event flags. Up to the first query of the mark, the transcripts are identical. For any fixed null transcript, at most $`T`$ different addresses are queried in $`T`$ calls. Consequently, the chance of transcript divergence is at most $`T/N`$. The probability of reporting a mark must differ by at least $`1-2\varepsilon`$ between the null and the mixture of marked inputs, so

```math
T\ge(1-2\varepsilon)N.
```

Thus the matched classical worst-case budget is $`\Theta_\varepsilon(N)`$, even with all classical records and arbitrary adaptation.

## Known controls and workspace

The quantum query count includes each phase-kickback call and each basis certificate. The supplied black box evaluates the unknown predicate and applies the stipulated noise. The remaining circuit prepares known index states, performs reflections, measures the candidate, and resets or reuses the work registers.

Let $`n=\lceil\log_2 N\rceil`$. In a structured implementation, suppose $`N=2^n`$, the bank label occupies $`s`$ high bits, and all $`2^s`$ banks have size $`2^{n-s}`$. All banks enter the short pool together or are searched individually. In the pooled case, Hadamards on the address prepare the uniform state. In the separate case, put the high bits in the chosen bank's known basis state and apply Hadamards to the low bits. The diffuser on the active bits is a reflection about zero conjugated by the same Hadamards. With $`k`$ active bits and $`k\ge2`$, zero phase can be implemented with $`2k`$ bit flips, one controlled phase, and a compute-uncompute chain of $`2(k-2)`$ Toffolis using $`k-2`$ clean scratch qubits. One active bit uses a Pauli phase conjugated by a bit flip. With zero active bits the bank is a singleton and a basis call suffices.

This implementation uses $`O(nQ_\varepsilon)`$ known gates for $`N\ge2`$, with an address register of $`n`$ qubits, one answer qubit, and at most $`\max(n-2,0)`$ clean scratch qubits. A Toffoli has constant cost in a standard faultless Clifford-plus-T library. The scratch resets at every reflection, and the same workspace serves successive trials. The classical address and counters need $`O(n)`$ bits at fixed error. This account excludes the construction cost of the supplied predicate oracle.

For a known selected set $`S`$, let $`A_S`$ be a reversible circuit that maps the all-zero address and workspace to the uniform state over $`S`$ with workspace reset. The reflection uses $`A_S`$, its inverse and a reflection about all zeros on the address and preparation workspace. With $`w_S`$ preparation scratch qubits and the same controlled-phase construction, it costs $`2G(A_S)+O(n+w_S)`$ known gates and $`O(n+w_S)`$ clean scratch. When $`A_S`$ acts as a unitary on the address and resets its scratch for every address input, the zero reflection may act on the address alone.

For a contiguous interval, one construction prepares the uniform binary string below its length by controlled rotations whose amplitudes are proportional to the square roots of the two prefix completion counts. It then adds the fixed start index. The rotations and their prefix controls use $`O(n^2)`$ known gates and $`O(n)`$ clean scratch with recomputation. For a union with an efficient known reversible relabeling, apply the relabeling after prefix preparation and charge its gates and scratch. Arbitrary layouts can have a costly description or state preparation, which remains part of the gate account. The construction uses no QRAM. If approximating known rotations from a finite gate set, reserve some error budget for synthesis and bound the sum of the implemented gate errors over the circuit.
