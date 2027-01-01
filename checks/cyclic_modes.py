"""Exact degree bounds for reflected nonzero frequencies over F_11."""

from itertools import combinations_with_replacement
from math import gcd, prod

def check(sign, limit):
    # Distinct primes encode the variables. Products encode monomials,
    # integer divisibility tests module divisibility, signs encode reflection.
    xs = [2, 3, 5, 7, 11, 13, 17]
    if sign == -1:
        xs[0] = 0
    vs = [19, 19*sign, 23, 29, 31 if sign == 1 else 0,
          29*sign, 23*sign]
    tags = set(map(abs, vs)) - {0}
    variables = [val for val in xs if val]
    degrees = {
        prod(block): degree
        for degree in range(limit+1)
        for block in combinations_with_replacement(variables, degree)
    }
    todo = [[] for degree in range(limit+1)]
    for idx in range(7):
        todo[1].append(
            [(xs[idx]*vs[idx], 7)] +
            [(xs[col-idx]*vs[col], -1) for col in range(7)]
        )
    for dist in range(4):
        quad = [(xs[idx]*xs[idx-dist], 1) for idx in range(7)]
        quad.append((xs[dist]*xs[-dist], -7))
        for tag in tags:
            todo[2].append([(mon*tag, val) for mon, val in quad])

    rules = {}
    for degree, pending in enumerate(todo):
        for terms in pending:
            row = {}
            for mon, val in terms:
                if mon:
                    key = abs(mon)
                    row[key] = (row.get(key, 0) +
                                (val if mon > 0 else -val)) % 11
            while row:
                lead = max(row)
                coeff = row.pop(lead) % 11
                if not coeff:
                    continue
                divisor = next((head for head in rules
                                if lead % head == 0), None)
                if divisor is not None:
                    scale = lead // divisor
                    for mon, val in rules[divisor].items():
                        key = mon*scale
                        row[key] = (row.get(key, 0) + coeff*val) % 11
                    continue
                tail = {mon: -val*pow(coeff, -1, 11) % 11
                        for mon, val in row.items() if val % 11}
                for head, other in rules.items():
                    common = gcd(lead, head)
                    left, right = head//common, lead//common
                    target = degree + degrees.get(left, limit+1)
                    if target <= limit:
                        todo[target].append(
                            [(mon*left, val) for mon, val in tail.items()] +
                            [(mon*right, -val) for mon, val in other.items()]
                        )
                rules[lead] = tail
                break

    return sum(
        all((mon*tag) % head for head in rules)
        for mon, degree in degrees.items() if degree == limit
        for tag in tags
    )

assert check(-1, 4) == 0
assert check(1, 7) == 1
