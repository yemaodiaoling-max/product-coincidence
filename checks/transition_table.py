"""Coverage of a proposed rule table only. This does not prove the transitions."""

from math import gcd

orders = set(range(6, 30036))

def hit(value):
    return any(value % prime == 0 for prime in (7, 11, 13))

base = {num for num in orders if
        num % 3 != 2 or num % 5 in (0, 3, 4)
        or num % 7 in (0, 3, 4, 5) or num % 11 == 4}
single = base | {num for num in orders if hit(num-1)}
prev = single | {num for num in orders
                 if num % 6 == 5 and hit(num-2)}
three = {num for num in orders
         if num % 6 == 2 and hit(num-3)}
seven = {num for num in orders
         if num % 6 == 2 and (num-7) % 11 == 0
         and gcd(7, num-7) == 1}
middle = prev | three
final = middle | seven

assert seven == {62+66*step for step in range(455)
                 if step % 7 != 5}
assert [len(part) for part in
        (base, single, prev, middle, final)] == [
            28470, 29166, 29422, 29502, 29546]
assert (len(seven), len(seven-prev),
        len((three & seven)-prev)) == (390, 48, 4)
assert len(seven-middle) == 44
assert len(orders-final) == 484
assert sorted(orders-prev)[:5] == [62, 86, 146, 212, 251]
assert 71 in single-base
assert set(range(63, 86)) <= prev
assert sorted(orders-final)[:2] == [86, 251]
print("OK")
