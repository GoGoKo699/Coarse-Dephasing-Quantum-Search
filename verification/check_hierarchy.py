#!/usr/bin/env python3
"""Finite checks for independent tree cuts. Only the Python standard library."""

from itertools import combinations
from math import asin, ceil, floor, isclose, log, log2, sin, sqrt
from random import Random


def cuts(first, size, comb):
    """List all cuts of a balanced tree or a tree that peels one leaf at a time."""
    root = (tuple(range(first, first + size)),)
    if size == 1:
        return [root]
    left = 1 if comb else size // 2
    a = cuts(first, left, comb)
    b = cuts(first + left, size - left, comb)
    return [root] + [x + y for x in a for y in b]


def cells_at_leaves(cut, n):
    occupied = [None] * n
    for cell in cut:
        for i in cell:
            assert occupied[i] is None
            occupied[i] = cell
    assert all(occupied)
    return occupied


def score_from_row(row):
    return min(max(x, 1 / sqrt(k)) for k, x in enumerate(sorted(row), 1))


def score_from_tail(law):
    # law consists of (outcome value, probability) pairs.
    return max(min(x, sum(p for y, p in law if y >= x)) for x, _ in law)


def profit(n, samples, weights, score, uniform=False):
    """Maximize progress directly from signed branch amplitudes.

    Work at a single address j with null amplitude 1. The quadratic form
    separates by mark. Reconstruct each parabola from its values at ±1
    and 0. Its maximum over complex inputs lies on the real line because
    the quadratic coefficient is nonpositive and the linear term real.
    """
    factors = [[1.] * n for _ in samples]
    for i in range(n):
        remaining = score[i]
        for e in sorted(range(len(samples)), key=lambda k: len(samples[k][i])):
            take = min(remaining, weights[e])
            remaining -= take
            factors[e][i] -= score[i] if uniform else take / weights[e]
        assert abs(remaining) < 1e-10

    maximum = 0.
    for j in range(n):
        for sign in (1, -1):
            total = 0.
            for i in range(n):
                phase = sign if i == j else 1
                gains = []
                for z in (1, -1):
                    post = 0.
                    for sample, factor, p in zip(samples, factors, weights):
                        amp = phase * z
                        if sample[i] == sample[j]:
                            amp *= factor[i]
                        post += p * (1 - amp)**2
                    gains.append(post - (1 - z)**2)
                # Gain at zero is zero. Write it as -A*z² + 2*B*z.
                a = -(gains[0] + gains[1]) / 2
                b = (gains[0] - gains[1]) / 4
                if a < 1e-12:
                    assert a > -1e-10 and abs(b) < 1e-10
                else:
                    total += score[i] * b**2 / a
            maximum = max(maximum, total)
    return maximum


def check_law(n, chosen, weights, nodes):
    samples = [cells_at_leaves(c, n) for c in chosen]
    # Directly count which cuts split each node.
    q = {b: sum(p for s, p in zip(samples, weights)
                if any(s[i] != s[b[0]] for i in b)) for b in nodes}
    score = [min(max(q[b], 1 / sqrt(len(b))) for b in nodes if i in b)
             for i in range(n)]
    h = 0.
    for i in range(n):
        row = [sum(p for s, p in zip(samples, weights) if s[i] != s[j])
               for j in range(n)]
        law = [(1 / sqrt(len(s[i])), p) for s, p in zip(samples, weights)]
        assert isclose(score[i], score_from_row(row))
        assert isclose(score[i], score_from_tail(law))
        h += sum(y * p for y, p in law)
    assert h / 2 <= sum(score) + 1e-10
    assert sum(score) <= sqrt(n * h) + 1e-10

    levels = [2.**floor(log2(t)) for t in score]
    bills = [0.] * n
    covered = []
    budget = 0.
    for a in sorted(set(levels)):
        eligible = [b for b in nodes if q[b] < 2 * a]
        for r in eligible:
            if any(set(r) < set(b) for b in eligible):
                continue
            group = [i for i in r if levels[i] == a]
            if not group:
                continue
            m = len(group)
            covered.extend(group)
            budget += sqrt(m) + 2 * a * m
            if m < 1 / a**2:
                for j in r:
                    charge = 1 / (a * len(r))
                    assert charge <= min(4*a, score[j]**2 / a) + 1e-10
                    bills[j] += charge
    assert sorted(covered) == list(range(n))
    assert all(b <= 8*t + 1e-10 for b, t in zip(bills, score))
    assert budget <= 11 * sum(score) + 1e-10
    value = profit(n, samples, weights, score)
    assert value <= 5 + 1e-10
    return value


def check_trees():
    rng = Random(192823)
    peak = 0.
    count = 0
    for n in range(1, 17):
        for comb in (False, True):
            all_cuts = cuts(0, n, comb)
            nodes = {b for c in all_cuts for b in c}
            for _ in range(14):
                chosen = rng.sample(all_cuts, min(10, len(all_cuts)))
                weights = [rng.randint(1, 49) for _ in chosen]
                weights = [w / sum(weights) for w in weights]
                peak = max(peak, check_law(n, chosen, weights, nodes))
                count += 1
    print(f"Checked {count} tree laws, maximum weighted drift {peak:.6f} <= 5")

    n = 64
    all_cuts = cuts(0, n, True)
    samples = [cells_at_leaves(c, n) for c in (all_cuts[0], all_cuts[-1])]
    good, bad = [profit(n, samples, [.5, .5], [.5] * n, u) for u in (False, True)]
    assert isclose(good, 2.25) and isclose(bad, 6.75)
    print(f"Fine outcomes give {good:.2f}, uniform damping fails at {bad:.2f}")


def prefix_cut(m, target):
    width = m**3
    root = list(range(m**4))
    parts = []
    while len(root) > width:
        low, high = root[:len(root)//2], root[len(root)//2:]
        if target * width in low:
            parts.append(high)
            root = low
        else:
            parts.append(low)
            root = high
    return parts + [root[k:k + m*m] for k in range(0, width, m*m)]


def check_prefixes():
    for m in (2, 4, 8):
        n = m**4
        family = [prefix_cut(m, j) for j in range(m)]
        hist = sorted(map(len, family[0]))
        assert hist == sorted([n // 2**k for k in range(1, int(log2(m)) + 1)]
                              + [m*m] * m)
        assert all(sorted(map(len, cut)) == hist for cut in family)

        def observed(cut_list):
            total = 0.
            # All addresses in the same block are related by symmetry.
            for i in range(0, n, m**3):
                hits = [0] * n
                for c in cut_list:
                    for j in next(b for b in c if i in b):
                        hits[j] += 1
                total += score_from_row([1 - h/len(cut_list) for h in hits]) * m**3
            return total

        fixed = observed(family[:1])
        fresh = observed(family)
        assert isclose(fixed, sum(map(sqrt, hist)))
        assert isclose(fresh, m**3)
        print(f"N={n}, score sums for fixed and fresh cuts {fixed:.6f}, {fresh:.6f}")


def check_trials():
    # Trace out the cut and result after each phase query. The four
    # possible cuts choose a whole block, halves, quarters or singletons.
    n = 256
    widths = (n, n//2, n//4, 1)
    weights = (61/64, 1/64, 1/64, 1/64)
    split = 1 - weights[0]
    rounds = floor(min(sqrt(n), 1/split) / 8)
    assert rounds >= 2
    rho = [[1/n] * n for _ in range(n)]
    for _ in range(rounds):
        queried = []
        for i in range(n):
            row = []
            for j in range(n):
                keep = sum(p for d, p in zip(widths, weights) if i//d == j//d)
                phase = -1 if (i == 0) != (j == 0) else 1
                row.append(rho[i][j] * keep * phase)
            queried.append(row)
        means = [sum(row)/n for row in queried]
        avg = sum(means)/n
        rho = [[queried[i][j] - 2*(means[i]+means[j]) + 4*avg for j in range(n)]
               for i in range(n)]
        assert isclose(sum(rho[i][i] for i in range(n)), 1.)
    hit = rho[0][0]
    clean = (1-split)**rounds * sin((2*rounds+1) * asin(1/sqrt(n)))**2
    assert hit + 1e-12 >= clean
    trials = ceil(log(3)/clean)
    assert (1-hit)**trials <= 1/3
    print(f"Verified restart, hit {hit:.6f} >= clean contribution {clean:.6f}")


def check_crossings():
    for n in (4, 6, 8, 10, 12):
        # Avoid double counting unordered bipartitions by anchoring leaf 0.
        halves = list(combinations(range(1, n), n//2-1))
        p = sum(1 not in h for h in halves) / len(halves)
        assert isclose(p, n/(2*(n-1)))
        proxy = score_from_tail([(1/sqrt(n//2), 1)])
        true = score_from_row([0] + [p]*(n-1))
        if n >= 8:
            assert true > proxy
    points = [(0, 0), (0, 1), (1, 1)]
    def deficit(j, k):
        return sum(x != y for x, y in zip(points[j], points[k])) / 2
    assert deficit(0, 2) > max(deficit(0, 1), deficit(1, 2))
    print("Crossing partitions violate the size or nesting tests as predicted")


if __name__ == "__main__":
    check_trees()
    check_prefixes()
    check_trials()
    check_crossings()
