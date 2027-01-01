"""Exact four-mode test for circulants in characteristic eleven."""

from itertools import combinations

indices = range(7)
pairs = tuple(combinations(indices, 2))


def add(row, vector, scale, shift=0):
    for column, value in vector.items():
        position = shift + column
        entry = (row.get(position, 0) + scale * value) % 11
        if entry:
            row[position] = entry
        else:
            row.pop(position, None)


def quotient(width, rows):
    rules = {}
    for row in rows:
        while row:
            lead = max(row)
            coefficient = row.pop(lead)
            if lead in rules:
                add(row, rules[lead], coefficient)
            else:
                factor = -pow(coefficient, -1, 11)
                rules[lead] = {
                    column: factor * value % 11
                    for column, value in row.items()
                }
                break

    images = []
    dimension = 0
    for position in range(width):
        if position in rules:
            vector = {}
            for column, value in rules[position].items():
                add(vector, images[column], value)
        else:
            vector = {dimension: 1}
            dimension += 1
        images.append(vector)

    return dimension, images


def check(frame, test_power=False):
    dimension = max(map(abs, frame))
    probes = [{column: 1} for column in range(dimension)]
    coordinates = [
        {} if tag == 0 else {abs(tag) - 1: 1 if tag > 0 else -1}
        for tag in frame
    ]

    rows = []
    for idx in indices:
        row = {}
        add(row, coordinates[idx], 7, idx * dimension)
        for column in indices:
            shift = ((column - idx) % 7) * dimension
            add(row, coordinates[column], -1, shift)
        rows.append(row)

    for degree in range(1, 8):
        if degree >= 2:
            rows = []
            for column in range(len(maps[0])):
                for left, right in pairs:
                    row = {}
                    add(row, maps[right][column], 1,
                        left * dimension)
                    add(row, maps[left][column], -1,
                        right * dimension)
                    rows.append(row)

                if degree == 2:
                    for dist in range(4):
                        row = {}
                        for idx in indices:
                            add(row, maps[idx - dist][column], 1,
                                idx * dimension)
                        add(row, maps[-dist][column], -7,
                            dist * dimension)
                        rows.append(row)

        previous = dimension
        dimension, images = quotient(7 * previous, rows)
        maps = [
            images[idx * previous:(idx + 1) * previous]
            for idx in indices
        ]

        if test_power:
            updated = []
            for vector in probes:
                row = {}
                for column, value in vector.items():
                    add(row, maps[1][column], value)
                    add(row, maps[6][column], value)
                    add(row, maps[0][column], -2 * value)
                updated.append(row)
            probes = updated

    if test_power:
        return sum(bool(vector) for vector in probes)
    return dimension


results = (
    check((1, 2, 3, 4, 4, 3, 2), test_power=True),
    check((0, 1, 2, 3, -3, -2, -1)),
    check((1, 1, 2, 3, 4, 3, 2)),
    check((1, -1, 2, 3, 0, -3, -2)),
)

print(results)
if results != (0, 0, 1, 0):
    raise ArithmeticError(results)
