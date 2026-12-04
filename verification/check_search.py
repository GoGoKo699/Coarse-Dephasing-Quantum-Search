#!/usr/bin/env python3
"""Finite checks of coarse-dephasing search using the standard library."""

from fractions import Fraction
from math import asin, ceil, isclose, log, pi, sin, sqrt
from random import Random


def restart_distribution(bank_of, marked, p, rounds):
    """Simulate the address density matrix with the noise records discarded.

    The bit oracle with its target in the minus state is a phase flip at the
    marked address. The next operation pinches between banks. We then reflect
    about the uniform state on this run's search space.
    """
    size = len(bank_of)
    rho = [[1 / size] * size for _ in bank_of]
    signs = [-1 if index == marked else 1 for index in range(size)]
    for _ in range(rounds):
        queried = [
            [
                rho[i][j] * signs[i] * signs[j]
                * (1 if bank_of[i] == bank_of[j] else 1 - p)
                for j in range(size)
            ]
            for i in range(size)
        ]
        row_sums = list(map(sum, queried))
        column_sums = list(map(sum, zip(*queried)))
        correction = 4 * sum(row_sums) / size**2
        rho = [
            [
                queried[i][j] - 2 * (row_sums[i] + column_sums[j]) / size
                + correction
                for j in range(size)
            ]
            for i in range(size)
        ]
    distribution = [rho[i][i] for i in range(size)]
    assert isclose(sum(distribution), 1, abs_tol=1e-10)
    assert all(-1e-10 <= probability <= 1 + 1e-10 for probability in distribution)
    return distribution


def check_certification():
    # Check each basis input of the XOR oracle, including both target values.
    # The output remains definite in all noise branches, even at p = 1.
    basis_checks = 0
    for marked in (None, 0, 1, 2, 3):
        banks = (0, 0, 1, 2)
        for address, measured_bank in enumerate(banks):
            for target in (0, 1):
                output = (address, target ^ (address == marked))
                for p in (0, 0.21, 1):
                    branches = {
                        (None, output): 1 - p,
                        (measured_bank, output): p,
                    }
                    for (flag, (index, bit)), mass in branches.items():
                        if mass > 0:
                            assert index == address
                            assert bit ^ target == (address == marked)
                            assert flag is None or flag == banks[index]
                    assert isclose(sum(branches.values()), 1)
                    basis_checks += 1
    return basis_checks


def check_restarts():
    # One representative mark per bank suffices: permuting addresses inside
    # any bank leaves its noise projector and uniform preparation invariant.
    layouts = ((1,), (2, 1, 3), (1,) * 70, (70, 5, 1), (90, 63, 2, 1))
    pooled_cases = 0
    protected_cases = 0
    for layout in layouts:
        for p in (0, 0.125, 0.2, 0.5, 0.8, 1):
            pool = [
                (bank, size) for bank, size in enumerate(layout)
                if p * sqrt(size) <= 1
            ]
            bank_of = [bank for bank, size in pool for _ in range(size)]
            size = len(bank_of)
            if size >= 2 and p <= 0.5:
                angle = asin(1 / sqrt(size))
                scale = min(sqrt(size), 1 / p) if p else sqrt(size)
                rounds = int(scale / 8)
                clean = (1 - p)**rounds * sin((2 * rounds + 1) * angle)**2
                assert clean + 1e-12 >= (rounds + 1)**2 / (4 * size)
                trials = ceil(4 * size * log(3) / (rounds + 1)**2)
                for bank, _ in pool:
                    mark = bank_of.index(bank)
                    hit = restart_distribution(bank_of, mark, p, rounds)[mark]
                    assert hit + 1e-12 >= clean
                    assert (1 - hit)**trials <= 1 / 3 + 1e-12
                    pooled_cases += 1
            for bank, width in enumerate(layout):
                if p * sqrt(width) <= 1:
                    continue
                angle = asin(1 / sqrt(width))
                rounds = int(pi / (4 * angle))
                hit = restart_distribution([bank] * width, 0, p, rounds)[0]
                assert isclose(hit, sin((2 * rounds + 1) * angle)**2, abs_tol=1e-10)
                assert (1 - hit)**2 <= 1 / 3 + 1e-12
                protected_cases += 1
    return pooled_cases, protected_cases


def norm_squared(vector):
    return sum(abs(value)**2 for value in vector)


def random_vector(rng, length):
    vector = [complex(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(length)]
    norm = sqrt(norm_squared(vector))
    return [value / norm for value in vector]


def check_weighted_progress():
    """Rebuild one compound call with explicit orthogonal history branches."""
    rng = Random(110629)
    weighted_cases = 0
    marked_cases = 0
    for widths in ((1,), (1, 2, 3), (4, 4), (2, 6, 3), (11, 1, 1, 1)):
        size = sum(widths)
        bank_of = [bank for bank, width in enumerate(widths) for _ in range(width)]
        # Coordinates consist of address, target in the plus/minus basis,
        # and an auxiliary two-level register. Index pairs can be entangled.
        bank_of_coordinate = [bank for bank in bank_of for _ in range(4)]
        for p in (0.003, 0.05, 0.2, 0.5, 1):
            for _ in range(200):
                null = random_vector(rng, 4 * size)
                weighted_drift = 0
                for mark, bank in enumerate(bank_of):
                    marked = random_vector(rng, 4 * size)
                    marked = [value * rng.uniform(0.3, 0.7) for value in marked]
                    lambda_b = min(1, 1 / (p * sqrt(widths[bank])))
                    weight = p * lambda_b
                    flipped = (4 * mark + 2, 4 * mark + 3)
                    queried = [
                        -value if index in flipped else value
                        for index, value in enumerate(marked)
                    ]
                    old = norm_squared(a - b for a, b in zip(null, marked))
                    quiet = (1 - p) * norm_squared(a - b for a, b in zip(null, queried))
                    recorded = 0
                    for outcome in range(len(widths)):
                        contraction = 1 - lambda_b if outcome == bank else 1
                        recorded += p * norm_squared(
                            a - contraction * b
                            for a, b, component in zip(null, queried, bank_of_coordinate)
                            if component == outcome
                        )
                    drift = quiet + recorded - old
                    mark_mass = norm_squared(null[index] for index in flipped)
                    bank_mass = norm_squared(
                        value for value, component in zip(null, bank_of_coordinate)
                        if component == bank
                    )
                    assert drift <= 8 * mark_mass / weight + 3 * weight * bank_mass + 1e-12
                    weighted_drift += weight * drift
                    marked_cases += 1
                assert weighted_drift <= 11 + 1e-12
                weighted_cases += 1
    return weighted_cases, marked_cases


def check_fidelity():
    p = Fraction(1, 3)
    for m in range(2, 1025, 2):
        layout_a = [1 + m * (5 * m // 2 - 1)] + [1 + m] * m
        layout_b = [1 + 3 * m**2 // 2, 1 + m * (2 * m - 1)] + [1] * (m - 1)
        n = 1 + 7 * m**2 // 2
        assert len(layout_a) == len(layout_b) == m + 1
        assert sum(layout_a) == sum(layout_b) == n
        fidelity_a = 1 - p + p * Fraction(sum(d**2 for d in layout_a), n**2)
        fidelity_b = 1 - p + p * Fraction(sum(d**2 for d in layout_b), n**2)
        assert fidelity_a == fidelity_b
        score_a = sqrt(n) + sum(min(float(p) * d, sqrt(d)) for d in layout_a)
        score_b = sqrt(n) + sum(min(float(p) * d, sqrt(d)) for d in layout_b)
        assert 0.5 * m**1.5 <= score_a <= 5 * m**1.5
        assert m <= score_b <= 6 * m
    return 512


if __name__ == "__main__":
    print(f"Exact basis-query certificates: {check_certification()}")
    pooled, protected = check_restarts()
    print(f"Pooled restart cases: {pooled}. Protected bank cases: {protected}.")
    weighted, marked = check_weighted_progress()
    print(f"Weighted progress checks: {weighted}. Marked-address checks: {marked}.")
    print(f"Matched-fidelity size pairs checked: {check_fidelity()}")
