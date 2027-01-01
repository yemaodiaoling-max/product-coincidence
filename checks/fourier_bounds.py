"""Reproduce the critical two-input distance and the history-preserving coupling.
Run with Python 3.10+ without -O. No third-party modules or experimental data.
"""
from fractions import Fraction
from math import sin, pi, cos, isclose, gcd


def cosine(theta):
    return cos(2*pi*theta)


def distance(p):
    t = pi / p**2
    return 2*cos(t/2)*sum(sin(s*t) for s in range(1, (p+1)//2))/(p*p*sin(p*t/2))


def index(j):
    return -(j+1)//2 if j%2 else j//2


def check(p):
    n = p*p
    middle = p//2
    centers = [index(k*p + middle) for k in range(p)]
    # The middle angles are equivalent up to sign to a rotated p-gon.
    offset = centers[0]
    matched = []
    for c in centers:
        z = c if (c-offset) % p == 0 else -c
        assert (z-offset) % p == 0
        matched.append(((z-offset)//p) % p)
    assert sorted(matched) == list(range(p))
    dist = 0.0
    for k in range(p):
        terms = [index(k*p+s) for s in range(p)]
        assert sorted(i % p for i in terms) == list(range(p))
        dist += sum(abs(cosine(i/n)-cosine(centers[k]/n)) for i in terms)/n
    assert isclose(dist, distance(p), rel_tol=0, abs_tol=2e-14)
    # Exhaust the endpoint offset, keeping each previous row residue.
    for offset_diff in range(p):
        delta = 1+p*offset_diff
        vector_rows = set()
        cyclic_rows = set()
        for j in range(n):
            h = index(j) % n
            s = h*pow(delta, -1, n) % n
            r = s % p
            q = (matched[j//p] - offset_diff*r) % p
            assert (delta*s) % n == h
            assert (q + offset_diff*r) % p == matched[j//p]
            # All earlier within-component differences still give the same ratio.
            assert (s*p-r*p) % n == 0
            vector_rows.add((q,r))
            cyclic_rows.add(s)
        assert len(vector_rows) == len(cyclic_rows) == n
    risk = Fraction(1,p+2)
    assert (1-risk)*Fraction(p-1,n-1) == risk
    print(p, "d/2 =", round(dist/2, 12), "one random pair minimax =",Fraction(1,p+2))


def compare(n, exponent):
    # Equal unknown phases may merge cosines. Every generic level has
    # multiplicity n/order; a merger can only double this number.
    for b in range(1,n):
        order = n//gcd(n,b)
        for mult in (1,2):
            divisible = mult*(n//order) % (n//exponent) == 0
            assert divisible == (order<=exponent and exponent%order == 0)


for p in (3,5,7,11,13,17,19,23,29,31,43):
    check(p)
for n in range(9, 250, 2):
    for exponent in range(3,n,2):
        if n%exponent == 0:
            compare(n,exponent)


# Two observed layers have identical final probabilities by a fixed labeling.
for p in (3, 5, 7, 11):
    for r in (1, -1):
        for q in range(p):
            assert abs(cosine(q/p+r/(p*p))-cosine(r*q/p+1/(p*p))) < 1e-12

# Odd prime-square cyclic scalar condition and symmetric vector construction.
for p in (3, 5, 7, 11, 13, 17, 19, 23, 29):
    mod = p*p
    allowed = []
    for a in range(mod):
        b = (1-a) % mod
        if a%p == 0 or b%p == 0:
            continue
        lam = (1-pow(a,-1,mod)-pow(b,-1,mod))%mod
        assert (lam**2%mod == 0) == ((a*a-a+1)%p == 0)
        if lam**2%mod == 0:
            allowed.append(a)
    assert bool(allowed) == (p==3 or p%3==1)
    r,s = next((i,j) for i in range(p) for j in range(p)
               if (i*i+j*j+3)%p==0)
    assert ((1+r)*(1-r)-s*s-4)%p == 0
# Enumerate component sizes up to the exact-budget boundary on small bins.
def pack(e, remaining, limit, bins=()):
    assert len(bins)<=3
    for size in range(2,min(limit,remaining+1)+1):
        loads = list(bins)
        idx = next((i for i,b in enumerate(loads) if b+size<=e),len(loads))
        if idx==len(loads):
            loads.append(0)
        loads[idx] += size
        pack(e,remaining-size+1,size,tuple(loads))

for e in range(3,18,2):
    pack(e,e-1,e)

print("PASS: coupling, two observed layers, arithmetic, packing and matching parameters")
