# Coarse Dephasing Quantum Search

**How much does quantum search slow down when the oracle leaks only part of the address?** The sizes of the address banks determine the optimal query cost. Two layouts can have the same measurement rate and average gate fidelity and still produce different search exponents.

There are $`N`$ addresses and at most one mark. The bit oracle acts first. With independent probability $`p`$ on each call, the oracle then measures which bank holds the queried address. Addresses in the same bank keep their relative coherence. If the known bank sizes are $`d_b`$, the optimal bounded-error number of oracle calls is

```math
\Theta\left(\sqrt N+\sum_b\min\{p\,d_b,\sqrt{d_b}\}\right).
```

The [algorithm](science/upper-bound.md) works with the measurement records hidden. The [lower bound](science/lower-bound.md) allows the full classical record and arbitrary coherent memory. The [matched layouts](science/layout-and-resources.md) require $`\Theta(N^{3/4})`$ and $`\Theta(\sqrt N)`$ calls at the same positive noise rate and the same address-channel average gate fidelity.

## Stationary renewal measurements

With a stationary alternating clock and revealed initial age, the optimal query count is $`\Theta(N^{27/40})`$ for the heterogeneous partition in the joint study. The strategy parks its coherent state at high-risk ages, and the matching adaptive lower bound allows the controller to use every bank outcome. For this clock, a partition-dependent threshold gives a matching strategy for arbitrary known bank sizes. [Joint proof](science/renewal-bank-search.md) · [Quantum-Search-Noise-Clocks](https://github.com/GoGoKo699/Quantum-Search-Noise-Clocks/blob/main/science/renewal-bank-search.md)

## Run the search

1. Pool the banks with $`d_b\le p^{-2}`$. Prepare the uniform superposition over the pool, run a short Grover trial, and read a candidate. Verify its bit by querying that address in the basis. Repeat on fresh states within the stated budget.
2. Search each larger bank individually. Calls preserve its within-bank superposition even on measurement rounds, so ordinary Grover iterations suffice. Verify each candidate with a basis query.
3. Return the first verified mark, or return `none` if the schedule ends without a verified mark. Every candidate verification counts as an oracle call.

The [circuit resource account](science/layout-and-resources.md) specifies the address preparation, diffusion gates, and work qubits for structured bank descriptions. The theorem assumes a supplied bit oracle.

## Read the science

Start with the [exact model and theorem](science/model.md), then follow the [construction](science/upper-bound.md), [adaptive converse](science/lower-bound.md), and [layout and implementation examples](science/layout-and-resources.md). The [science guide](science/README.md) and [related work](references/RELATED_WORK.md) connect the results to earlier search models.

## Learn the project

The educational anchor is Andrew M. Childs's *Lecture Notes on Quantum Algorithms*, dated 17 April 2025. The [Childs bridge](learning/CHILDS_BRIDGE.md) leads from oracle representations and Grover rotations to partial address measurement and the damped progress proof. The [30 milestones](learning/MILESTONES.md) work through the model, algorithm, converse, and examples.

## Reproduce the finite checks

Read the [verification guide](verification/README.md) and run:

```bash
python3 verification/check_search.py
```

The joint renewal theorem has a separate verifier for recorded-channel drift, the stationary inverse-hazard moment, and the optimal partition threshold. [Renewal verifier](https://github.com/GoGoKo699/Quantum-Search-Noise-Clocks/blob/main/verification/check_renewal_bank_search.py)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
