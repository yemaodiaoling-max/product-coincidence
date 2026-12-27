"""Exact checks for note 21. No third-party packages."""
from fractions import Fraction as F
from itertools import permutations


def verify_cyclic(n, lam):
    # a,d are the two roots. Work with the symmetric functions a+d, ad.
    alpha = 1 / lam
    s, t = 1 - (n - 1)*alpha + n*alpha**2, alpha**2
    assert 2*alpha < s < 1 and t > 0 and s*s > 4*t
    b = (1 - s + t) / (n - 1)**2
    r0 = t + (n - 1)*b
    r1 = (s - 2*t)/(n - 1) + (n - 2)*b
    assert r0 == lam*t == alpha and r1 == lam*b
    assert r0 + (n-1)*r1 == 1
    assert (r0-F(1,n))**2 + (n-1)*(r1-F(1,n))**2 == (1-n*alpha)**2/(n*(n-1))


G = list(permutations(range(3)))
def compose(g,h):
    return tuple(g[i] for i in h)


def conv(p,q):
    r = dict.fromkeys(G, F(0))
    for g in G:
        for h in G:
            r[compose(g,h)] += p[g]*q[h]
    return r


def verify_group(t):
    b = 1, 1-t, 1+t
    q = {g:F(b[g[0]],6) for g in G}
    lam = sum(1/F(b[g[0]]) for g in G)
    p = {g:1/(lam*b[g[0]]) for g in G}
    assert sum(p.values()) == sum(q.values()) == 1
    assert set(conv(p,q).values()) == {F(1,6)}
    assert all(lam*p[g]*q[g] == F(1,6) for g in G)
    assert len(set(conv(q,p).values())) > 1
    if t == F(1,2):
        print("S3", "lambda", lam, "q*p", list(conv(q,p).values()))


if __name__ == "__main__":
    for n in range(2,101):
        for a in [F(1,1000),F(1),F(4,3),F(100)]:
            verify_cyclic(n, n+a)
    for k in range(1,100):
        verify_group(F(k,100))
    print("OK: 396 cyclic checks, 99 S3 checks")
