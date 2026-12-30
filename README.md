# Coarse Dephasing Quantum Search

**Can two devices measure the same bank sizes on every call and still have different quantum search costs?** Yes. In one family, a device that always measures the same part of memory at high resolution allows a square-root search. Moving that fine measurement to a fresh random block can require $`\Theta(N^{3/4})`$ queries even with a full classical report after every call. The $`N^{1/4}`$ gap is the largest possible for independent cuts of known address trees with matching cell sizes.

## Changing the measurement resolution

There are $`N`$ addresses and at most one mark. Each call applies the bit oracle and then measures the address. A fresh random partition into nodes of a known tree specifies which addresses remain coherent. For a node $`B`$, let $`q_B`$ be the probability that a call splits it into smaller cells. At fixed worst-case error $`0\lt\epsilon\lt1/2`$, the optimal query count is

```math
\Theta_\epsilon\left(\sum_{i=1}^N
  \min_{B\ni i}\max\{q_B,|B|^{-1/2}\}\right).
```

Each address trades off a large search region against its risk of losing coherence. Group addresses with comparable costs inside regions that rarely split, run short Grover trials and verify every candidate. This schedule needs no measurement records. The [proof](science/hierarchical-search.md) allows adaptive use of all post-call records in the lower bound.

For example, on 256 addresses both devices can measure cells of sizes 128, 64, 16, 16, 16 and 16 every time. The [matched family and calibration](science/calibration.md) show how pairwise interference distinguishes their search costs and why the tree assumption matters. Calibration calls and known-control gates are priced separately.

## Fixed banks

For one fixed partition, the bit oracle acts first. With independent probability $`p`$ on each call, the oracle then measures which bank holds the queried address. Addresses in the same bank keep their relative coherence. If the known bank sizes are $`d_b`$, the optimal bounded-error number of oracle calls is

```math
\Theta\left(\sqrt N+\sum_b\min\{p\,d_b,\sqrt{d_b}\}\right).
```

The [algorithm](science/upper-bound.md) works with the measurement records hidden. The [lower bound](science/lower-bound.md) allows the full classical record and arbitrary coherent memory. The [matched layouts](science/layout-and-resources.md) require $`\Theta(N^{3/4})`$ and $`\Theta(\sqrt N)`$ calls at the same positive noise rate and the same address-channel average gate fidelity.

## Stationary renewal measurements

With a stationary alternating clock and revealed initial age, the optimal query count is $`\Theta(N^{27/40})`$ for the heterogeneous partition in the joint study. The strategy parks its coherent state at high-risk ages, and the matching adaptive lower bound allows the controller to use every bank outcome. For this clock, a partition-dependent threshold gives a matching strategy for arbitrary known bank sizes. [Joint proof](science/renewal-bank-search.md) · [Quantum-Search-Noise-Clocks](https://github.com/GoGoKo699/Quantum-Search-Noise-Clocks/blob/main/science/renewal-bank-search.md)

## Run the fixed-bank search

1. With positive measurement probability, pool the banks with $`d_b\le p^{-2}`$. When the probability is zero, pool everything. Prepare the uniform superposition over the nonempty pool, run a short Grover trial, and read a candidate. Verify its bit by querying that address in the basis. Repeat on fresh states within the stated budget.
2. Search each larger bank individually. Calls preserve its within-bank superposition even on measurement rounds, so ordinary Grover iterations suffice. Verify each candidate with a basis query.
3. Return the first verified mark, or return `none` if the schedule ends without a verified mark. Every candidate verification counts as an oracle call.

The [circuit resource account](science/layout-and-resources.md) specifies the address preparation, diffusion gates, and work qubits for structured bank descriptions. The theorem assumes a supplied bit oracle.

## Read the science

For changing resolution, start with the [tree model and query law](science/hierarchical-search.md), then read the [sharp separation and calibration limits](science/calibration.md). For fixed banks, start with the [exact model and theorem](science/model.md), then follow the [construction](science/upper-bound.md), [adaptive converse](science/lower-bound.md), and [layout and implementation examples](science/layout-and-resources.md). The [science guide](science/README.md) and [related work](references/RELATED_WORK.md) connect the results to earlier search models.

## Learn the project

The educational anchor is Andrew M. Childs's *Lecture Notes on Quantum Algorithms*, dated 17 April 2025. The [Childs bridge](learning/CHILDS_BRIDGE.md) leads from oracle representations and Grover rotations to partial address measurement and the damped progress proof, with a worked example of a moving measurement. The [30 milestones](learning/MILESTONES.md) work through the model, algorithm, converse, and examples.

## Reproduce the finite checks

Run both standard-library checks from the repository root. The [verification guide](verification/README.md) explains the expected output.

```bash
python3 verification/check_search.py
python3 verification/check_hierarchy.py
```

The joint renewal theorem has a separate verifier for recorded-channel drift, the stationary inverse-hazard moment, and the optimal partition threshold. [Renewal verifier](https://github.com/GoGoKo699/Quantum-Search-Noise-Clocks/blob/main/verification/check_renewal_bank_search.py)

## A filter beats independent Grover restarts

When the mark moves but typically survives many bank trials, a weak test of the uniform direction gives coefficient at least 1.47530, above the fixed-restart value 1.44922. The optimal coefficient is open.

[Derivation](science/filtered-search.md) · [Moving-Target-Quantum-Search](https://github.com/GoGoKo699/Moving-Target-Quantum-Search)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
