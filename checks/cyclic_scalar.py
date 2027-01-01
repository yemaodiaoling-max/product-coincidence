"""Cyclic determinant reduction. Recompute coefficients at 5 and 7 only."""

from itertools import combinations, product
from math import comb, gcd, prod
import numpy as np

counts = {
    5: (44, 11),
    7: (3297, 485),
    11: (259377495, 23581257),
    13: (161792326164, 12445595323),
}
# Nonzero-determinant projective counts, indexed by x in the prime field.
old_points = {
    5: [552, 565, 575, 529, 464],
    7: [109671, 109425, 110275, 110470, 109749, 110363, 95244],
}

def census(prime, first, expected):
    order = prime - 1
    numerator = 0
    for exponent in range(order):
        dim = gcd(order, exponent)
        period = order // dim
        numerator += ((period - 1) * (prime**dim - 1)
                      + prime**(dim - first) - 1)
    assert numerator == expected * order**2
    count = mass = 0
    seen, reps = set(), []
    for size in range(1, order - first + 1):
        for support in combinations(range(first, order), size):
            lead = support[0]
            stab, choices = order, []
            for index in support[1:]:
                reduced = gcd(stab, index - lead)
                choices.append(range(order * reduced // stab))
                stab = reduced
            width = order // stab
            amount = prod(map(len, choices))
            assert amount * width == order**(size - 1)
            count += amount
            mass += amount * width
            if prime > 7:
                continue
            generator = 2 if prime == 5 else 3
            for tail in product(*choices):
                vec = [0] * (order - first)
                for index, power in zip(support, (0,) + tail):
                    vec[index - first] = pow(generator, power, prime)
                orbit = {
                    tuple(value * pow(unit, (index - lead) % order,
                                      prime) % prime
                          for index, value in enumerate(vec, first))
                    for unit in range(1, prime)
                }
                assert len(orbit) == width and seen.isdisjoint(orbit)
                seen.update(orbit)
                reps.append((vec, width))
    assert count == expected
    assert mass == (prime**(order - first) - 1) // order
    if prime <= 7:
        assert len(reps) == count and len(seen) == mass
    print("orbit", prime, first, count, mass)
    return reps

def contribution(prime, vector):
    # Work in the power basis on the additive group. Polynomial arrays
    # below are truncated modulo lambda**p, in ascending degree order.
    order, size = prime - 1, prime - 2
    half = pow(2, -1, prime)
    vec = np.array(vector, dtype=np.int64)
    matrix = np.zeros((size, size), dtype=np.int64)
    for index, value in enumerate(vector, 1):
        for col in range(1, order):
            degree = (index + col) % order
            if degree:
                factor = -1 - (-1)**col * comb(index, order - col)
                matrix[degree - 1, col - 1] = factor * value % prime

    term, even, pair = np.zeros((3, prime), dtype=np.int64)
    term[order] = 1
    identity = np.eye(size, dtype=np.int64)
    prev = identity
    for step in range(1, size + 1):
        moment = (prev @ vec)[::-1] % prime
        pair[size - step] = -(vec @ moment) % prime
        even[size - step] = -2 * (vec[1::2] @ moment[1::2]) % prime
        block = matrix @ prev % prime
        coeff = int(np.trace(block)) * pow(step, -1, prime) % prime
        term[order - step] = coeff
        prev = (coeff * identity - block) % prime
    assert not prev.any()

    def mul(left, right):
        return np.convolve(left, right)[:prime] % prime

    one = np.zeros(prime, dtype=np.int64)
    one[0] = 1
    main = (term + even) % prime
    total = (term + pair) % prime
    square = mul(pair, pair)
    powers = [one]
    for _ in range(order):
        powers.append(mul(powers[-1], main))
    series = [one, half * total % prime]
    for degree in range(2, prime):
        next_poly = ((2 * degree - 1) * half * mul(total, series[-1])
                     - (degree - 1) * half**2 * mul(square, series[-2]))
        series.append(next_poly * pow(degree, -1, prime) % prime)
    result = np.array([
        mul(powers[order - degree], series[degree])[order]
        for degree in range(prime)
    ], dtype=np.int64)

    for point in range(prime):
        shifted = (main - point * half * pair) % prime
        disc = (mul(shifted, shifted) - point * mul(main, term)) % prime
        direct = one
        for _ in range(order // 2):
            direct = mul(direct, disc)
        assert direct[order] == sum(
            int(value) * pow(point, degree, prime)
            for degree, value in enumerate(result)
        ) % prime
    if vector == [1] + [0] * (size - 1):
        assert result.tolist() == [0] * (order - 1) + [prime - 2, 0]
    return result

for prime, (old_count, new_count) in counts.items():
    census(prime, 0, old_count)
    representatives = census(prime, 1, new_count)
    if prime > 7:
        continue
    order = prime - 1
    shifted = sum(width * contribution(prime, vec)
                  for vec, width in representatives) % prime
    actual = [
        sum(comb(degree, index) * int(shifted[degree])
            for degree in range(index, prime)) % prime
        for index in range(prime)
    ]
    values = [value % prime for value in old_points[prime]]
    expected = [values[0]] + [
        -sum(pow(point, order - index, prime) * value
             for point, value in enumerate(values)) % prime
        for index in range(1, prime)
    ]
    assert actual == expected
    assert all(sum(value * pow(point, degree, prime)
                   for degree, value in enumerate(actual)) % prime == target
               for point, target in enumerate(values))
    print("coefficients", prime, actual, "OK")
