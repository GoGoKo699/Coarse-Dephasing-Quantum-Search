# From Grover reflections to bank-dephased search

A search oracle can leak the bank containing a queried address while preserving coherence among addresses of that bank. A Grover run inside one bank then proceeds undisturbed. A run spanning banks has a different tradeoff because longer runs permit more chances for a bank measurement.

The educational anchor is Andrew M. Childs's *Lecture Notes on Quantum Algorithms*, dated 17 April 2025. The [author's page](https://www.cs.umd.edu/~amchilds/qa/) and [author-hosted notes](https://www.cs.umd.edu/~amchilds/qa/qa.pdf) provide the source. Page numbers in the table are printed pages. The [milestone map](MILESTONES.md) traces the project's contributions from these foundations.

## Targeted reading

| Childs | How it enters the project |
|---|---|
| [Section 19.1, p. 87](https://www.cs.umd.edu/~amchilds/qa/qa.pdf#page=95) | Grover's algorithm starts with a uniform state and alternates a marked-set reflection with a uniform-state reflection. This supplies the clean dynamics inside a bank and during an event-free run. |
| [Section 21.1, p. 97](https://www.cs.umd.edu/~amchilds/qa/qa.pdf#page=105) | The query model charges calls to an input oracle. Known state preparations and reflections have their own implementation costs. |
| [Section 21.2, p. 98](https://www.cs.umd.edu/~amchilds/qa/qa.pdf#page=106) | Reversible bit access supports both phase kickback on a search step and a direct membership test on a measured candidate. |
| [Section 23.1, pp. 109–110](https://www.cs.umd.edu/~amchilds/qa/qa.pdf#page=117) and [Section 23.3, pp. 113–114](https://www.cs.umd.edu/~amchilds/qa/qa.pdf#page=121) | Per-call progress compares algorithms at different inputs. The clean example already isolates the same zero-or-one-mark promise. |

Childs supplies the clean foundations. The [bank measurement model](../science/model.md), [pooled search](../science/upper-bound.md), and [weighted lower bound](../science/lower-bound.md) are developed here.

## Translate the oracle and the reflections

Let $`i`$ denote an address and $`z`$ the bit-oracle response. The reversible call sends $`|i,z\rangle`$ to $`|i,z\oplus f(i)\rangle`$. Preparing the response in $`|-\rangle=(|0\rangle-|1\rangle)/\sqrt{2}`$ gives the address phase $`(-1)^{f(i)}`$. This phase operator is the negative of the marked-set reflection as Childs writes it in Section 19.1. The global sign leaves the measured search probabilities unchanged. In a full bit-oracle proof, the single-mark reflection is $`I-2Q_x`$, where $`Q_x`$ projects onto address $`x`$ and response $`|-\rangle`$ together.

A candidate test sends a definite address through the same oracle, with the response initialized in $`|0\rangle`$. The response then holds the exact bit $`f(i)`$. Bank dephasing acts on the address alone, so a verification call costs one query and succeeds with certainty on the correct candidate.

On a known search set $`S`$ of size $`m\ge2`$, let $`|s_S\rangle`$ denote its uniform state. With a single mark in $`S`$, the clean steps stay in the plane spanned by the marked address and the uniform state on the other addresses. Writing $`\theta=\arcsin(1/\sqrt m)`$ gives

```math
\Pr(\text{sample the mark after }r\text{ clean iterations})
=\sin^2((2r+1)\theta).
```

The initial angle is $`\theta`$. A phase query followed by the reflection about $`|s_S\rangle`$ adds $`2\theta`$. Together these steps explain both a full Grover run and the smaller success probability of a deliberately short run.

## One complete bank example

Take two four-address banks $`A`$ and $`B`$ and let a bank measurement occur after every call. The channel preserves each same-bank matrix block and removes both off-diagonal bank blocks. A uniform superposition over all eight addresses would therefore become a mixture of the two uniform bank states immediately upon measurement.

Start instead in $`|s_A\rangle`$ and set the oracle response to $`|-\rangle`$. The address remains in $`A`$ during the call, so measuring its bank has the deterministic outcome $`A`$ and leaves the search state intact. If $`A`$ holds the mark, then $`\theta=\pi/6`$ and one Grover iteration gives success probability $`\sin^2(3\theta)=1`$. Measure the address and verify it with a second call. If $`A`$ is empty, the candidate fails the same verification. Repeat this procedure for $`B`$ if needed. This example uses at most four calls, including the two possible verification calls, and reports absence if both candidates fail.

The general algorithm also has a regime in which it is worth searching several banks together. On a union of $`m`$ pooled addresses, choose $`r`$ of order at most both $`\sqrt{m}`$ and $`1/p`$. The event-free component has probability $`(1-p)^r`$, bounded below by a constant on the chosen run scale when $`p\le 1/2`$. On that component, sampling the mark has probability of order $`(r+1)^2/m`$. The algorithm repeats fresh attempts and verifies each sample. The probability of the event-free component certifies part of the actual success probability, so the procedure can leave the measurement record unread.

## From clean progress to weighted histories

In the clean lower bound, a query can move the marked run away from the null run only through the component at the marked address. Squared address amplitudes in the null run sum to at most one over all possible marks. The square-root lower bound follows from this per-call limit and the final separation between null and marked probabilities of reporting absence.

The noisy proof follows the same two-input comparison, retaining a mathematical copy of each bank measurement outcome. It reduces the amplitude of a marked-input history by a fixed factor whenever that history records a measurement of the bank containing the mark. The reduced marked state is a proof device. Per call, damping supplies a negative squared-norm term that absorbs the query's cross term in the marked bank. The complementary cost comes from the null state's weight on that bank.

Choose the damping strength separately for each bank of size $`d_b`$. The associated contribution is $`\min\{p d_b,\sqrt{d_b}\}`$. Summing these terms against a shared per-call progress bound explains why an optimal strategy is sensitive to the full size profile. The [lower-bound derivation](../science/lower-bound.md) supplies the equations and shows how the conclusion holds even when every bank outcome is available to the algorithm.

The [layout examples](../science/layout-and-resources.md) connect this profile to the equal-fidelity separation and distinguish oracle-call accounting from the cost of implementing known controls for a supplied partition.

## When the measured block moves

Write a four-bit address as a high bit and three lower bits. The high bit identifies a half of eight addresses. A measurement leaves one half intact and splits the other into two cells of four according to the second bit. The sizes are always 8, 4 and 4.

If the measurement always splits the left half, each left address can use a protected set of four, and each right address a protected set of eight. The [tree theorem](../science/hierarchical-search.md) assigns costs $`1/2`$ and $`1/\sqrt8`$ per address respectively. Their sum is $`4+\sqrt8`$.

Now flip a fresh fair coin on each call to choose which half to split. For an address in either half, the choices are

| Search region | Split probability | Inverse square root of size | Larger term |
| --- | --- | --- | --- |
| All 16 addresses | 1 | 1/4 | 1 |
| Its half of eight | 1/2 | $`1/\sqrt8`$ | 1/2 |
| Its cell of four | 0 | 1/2 | 1/2 |
| Just that address | 0 | 1 | 1 |

The best value is $`1/2`$ everywhere. The sum is eight. These sums predict the query scale up to constant factors. In the moving case there is also a concrete exact schedule. Search the four protected cells in order, with one Grover iteration and one verification in each. Childs §19.1 gives the two reflections and the earlier four-address calculation gives unit success in a cell containing the mark. On the empty input all four checks fail, at a total cost of eight calls.

A two-address experiment sees the change directly. Choose two addresses in different cells of the right half. With the bit response in the plus state, the XOR is inert. Interference of the two addresses gives the antisymmetric outcome with probability zero under the fixed left split and $`1/4`$ under the moving split. This costs one call per trial. [Calibration](../science/calibration.md#calibration-with-two-addresses) relates the full set of these measurements to the cost law.

To see how the adversary comparison changes, take a hypothetical mark in that right half under the moving split. Its finest outcome, a four-address cell, appears with probability $`1/2`$, exactly its cost per address. The proof attenuates only histories reporting this cell. That keeps the charge to unrelated addresses small. For larger trees the [converse](../science/hierarchical-search.md#adaptive-converse) allocates the required probability mass from fine to coarse outcomes and allows a partial attenuation on the last one. The [schedule](../science/hierarchical-search.md#search-schedule) groups similar costs without paying for each tree level separately.

## Carry the argument to a renewal clock

Keep the Grover iterate from Childs §19.1 and store its address in protected memory between active calls. At a known even age where the event hazard is sufficiently low, a charged XOR call advances the coherent search state. At other ages a charged basis-address call advances the clock while the stored state stays in memory. Inside one bank, every age is suitable because the bank measurement preserves the state.

For the adversary argument from Childs §23, first condition on the exogenous age and event flags. Keep separate copies of the bank outcomes, which may depend on the marked input. The one-step measurement probability becomes the current age's hazard, while damping still acts on the record of the bank containing the hypothetical mark. Averaging the resulting progress inequality over stationary ages gives the matching bound. [Renewal bank proof](../science/renewal-bank-search.md) · [Quantum-Search-Noise-Clocks](https://github.com/GoGoKo699/Quantum-Search-Noise-Clocks/blob/main/science/renewal-bank-search.md)

## A filter beats independent Grover restarts

Read Andrew Childs, [*Lecture Notes on Quantum Algorithms*](https://www.cs.umd.edu/~amchilds/qa/qa.pdf), 17 April 2025, §§19.1 and 21.1–21.2. Write the attenuated Grover vector before normalization. Compute the expected empty-bank cost including the last verification query. Then follow the [joint argument](../science/filtered-search.md).
