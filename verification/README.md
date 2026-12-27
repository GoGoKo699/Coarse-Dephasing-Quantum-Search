# Verify the finite calculations

Run both scripts from the repository root with Python 3.9 or later. They use only the standard library. Leave assertions enabled.

```sh
python3 verification/check_search.py
python3 verification/check_hierarchy.py
```

## Fixed banks

The first script checks 120 basis certificates, 310 pooled runs, 23 protected cases, 5,000 weighted progress calculations, 40,000 marked-address calculations and 512 paired layouts.

- **Search.** The verifier propagates address density matrices through the phase kickback, the unobserved bank measurement and the Grover reflection. It checks the event-free success guarantee and the resulting verified restart budget. Runs inside one bank match the noiseless Grover probability even when every call is measured. The basis-query check uses the XOR response and the exact measurement branches.
- **Lower bound.** Seeded complex vectors include a target and an auxiliary register. The verifier computes the distance change using each orthogonal measurement branch, including the damping in the bank of the mark. It checks the single-mark bound and the weighted sum across all marks for each tested draw.
- **Fidelity.** Exact rational arithmetic checks equality of the address-channel entanglement fidelity across the two bank layouts for even family parameters from 2 through 1,024. The same check evaluates the predicted query scale for both layouts.

## Independent cuts of a tree

The second script, [check_hierarchy.py](check_hierarchy.py), builds the cuts directly. It checks the [query law](../science/hierarchical-search.md) and the [calibration examples](../science/calibration.md).

- **Tree costs.** For 448 seeded laws on balanced and highly skewed trees of 1 through 16 leaves, compare three calculations. Minimize over ancestor nodes, take the tail threshold of the measured cell size at each address, and sort the pairwise interference deficits. Verify that search groups cover each address once and check the small-group charges across scales.
- **Adaptive progress.** In each address and response sector, evaluate the signed query on separate cut branches. With the null amplitude normalized to one, reconstruct each quadratic in a marked amplitude from the values at zero and both signs of one. Maximize over the free marked amplitudes. The weighted maximum must stay below five. For 64 addresses with the root cut or singleton cut equally likely, attenuating fine outcomes gives 2.25. Spreading the same attenuation uniformly over all outcomes gives 6.75 and fails this test.
- **Matched instruments.** Check identical cell-size lists and compute the two sums from observed separation probabilities. For 256 addresses expect about 35.313708 for the fixed block and 64 for the fresh choice. These sums determine query order up to constant factors.
- **Restart dynamics.** Propagate a 256-address density matrix through two Grover iterations with fresh measurements at four resolutions. The hit probability is about 0.089390, above the clean contribution of 0.085973. Check that the resulting verified restart budget bounds failure by one third.
- **Crossing partitions.** Enumerate balanced splits for even sizes through 12. Check that the physical cell-size rule disagrees with the hidden channel, and that the row-or-column model violates the strong triangle inequality.

See the [science guide](../science/README.md) for the proofs of the query law and the fidelity separation. The finite checks exercise the channel and calculations used in those proofs.

## Renewal clock

For the joint renewal theorem, the companion verifier checks weighted recorded-channel progress, the stationary inverse-hazard moment and the partition threshold on finite instances. [Renewal proof](../science/renewal-bank-search.md) · [Companion verifier](https://github.com/GoGoKo699/Quantum-Search-Noise-Clocks/blob/main/verification/check_renewal_bank_search.py)
