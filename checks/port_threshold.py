"""Exact rotation profiles and boundary partners. See docs/notes/ports.md."""
from fractions import Fraction as F

def error(meet, serial):
    return 1 - sum(serial) + sum(abs(c-s) for c, s in zip(meet, serial))

for k in range(51, 101):
    x = F(k, 100)
    meet = ((1-x)**2, x*x)
    m = sum(meet)
    peak = min(x*x, 4*x*(1-x))
    t = error(meet, (1-peak, peak))
    assert t == max(1-m, 4*m-3+(2*x-1))
    assert (t == F(8, 25)) == (k == 80)
    assert t >= F(8, 25)

for k in range(101):
    power = F(k, 100)
    # With an extra port, route the rest of the partner's power there.
    assert error([F(1, 25), F(16, 25)], [F(9, 25), F(16, 25)]) == F(8, 25)
    assert error([16*power/25, power/25, 0],
                 [16*power/25, 9*power/25, 1-power]) == 1-17*power/25
print("PASS: fixed-overlap envelope and partner error")
