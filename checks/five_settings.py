"""Synthetic checks of the sorted deviation test, including worst phases."""
import numpy as np


def statistic(data, p):
    blocks = np.sort(data, axis=-1).reshape(-1, p, p)
    return np.abs(blocks - blocks[:, :, [p//2]]).sum(axis=(1, 2))


for p in (3, 5, 7, 11):
    n = p*p
    t = np.pi/n
    d = (2*np.cos(t/2)/(n*np.sin(np.pi/(2*p)))
         * np.sin(t*np.arange(1, 1+p//2)).sum())
    phase = np.linspace(0, t, 137)[:, None]
    rows = np.arange(n)
    for order in (p, n):
        prob = (1+np.cos(phase + rows*2*np.pi/order))/n
        score = statistic(prob, p)
        expect = d*np.cos(phase[:, 0]-t/2)/np.cos(t/2) if order == n else 0
        assert np.max(np.abs(score-expect)) < 2e-13
        changed = (1-d/5)*prob
        changed[:, 0] += d/5
        assert np.max(np.abs(changed-prob).sum(axis=1)) < d/2
        assert np.all((statistic(changed, p) > d/2) == (order == n))
    for vector in (False, True):
        scores = []
        for b in [p*i for i in range(1, p)] + [1]:
            numerator = (rows % p)*(b % p) + (rows//p)*(b//p) if vector else rows*b
            angles = 2*np.pi*numerator/(p if vector else n) + b**2/37
            scores.append(statistic((1+np.cos(angles))/n, p)[0])
        assert max(scores[:-1]) < 1e-12
        assert bool(max(scores) < d/2) == vector
    print(p, "tolerance", d/2)
