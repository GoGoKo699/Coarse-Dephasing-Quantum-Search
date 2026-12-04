# Verify the finite calculations

From the repository root, run the following command with Python 3. It uses only the standard library.

```sh
python3 verification/check_search.py
```

- **Search.** The verifier propagates address density matrices through the phase kickback, the unobserved bank measurement and the Grover reflection. It checks the event-free success guarantee and the resulting verified restart budget. Runs inside one bank match the noiseless Grover probability even when every call is measured. The basis-query check uses the XOR response and the exact measurement branches.
- **Lower bound.** Seeded complex vectors include a target and an auxiliary register. The verifier computes the distance change using each orthogonal measurement branch, including the damping in the bank of the mark. It checks the single-mark bound and the weighted sum across all marks for each tested draw.
- **Fidelity.** Exact rational arithmetic checks equality of the address-channel entanglement fidelity across the two bank layouts for even family parameters from 2 through 1,024. The same check evaluates the predicted query scale for both layouts.

See the [science guide](../science/README.md) for the proofs of the query law and the fidelity separation. The finite checks exercise the channel and calculations used in those proofs.

For the joint renewal theorem, the companion verifier checks weighted recorded-channel progress, the stationary inverse-hazard moment and the partition threshold on finite instances. [Renewal proof](../science/renewal-bank-search.md) · [Companion verifier](https://github.com/GoGoKo699/Quantum-Search-Noise-Clocks/blob/main/verification/check_renewal_bank_search.py)
