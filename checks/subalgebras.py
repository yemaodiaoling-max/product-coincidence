"""Python 3.10+，只用标准库。默认不写盘，--save 将重建 data 目录的两份 CSV。"""
from collections import Counter
from functools import cache
from math import comb
from pathlib import Path
import csv
import sys


@cache
def stirling(k, r):
    if r < 0 or r > k:
        return 0
    if k == 0:
        return 1
    return r * stirling(k-1, r) + stirling(k-1, r-1)


@cache
def allowed(k, s, t):
    """固定 k 个枢纽。s 个源与 t 个汇均有标签，每对公共枢纽至多一个。"""
    if s > t:
        return allowed(k, t, s)
    subsets = range(1, 1 << k)
    if not s:
        return len(subsets)**t
    # 对每个可能的源邻集，预存与之相容的所有汇邻集，按位求交。
    masks = [sum(1 << (y-1) for y in subsets if (x & y).bit_count() <= 1)
             for x in subsets]
    states = {(1 << len(subsets))-1: 1}
    for _ in range(s):
        updated = Counter()
        for mask, count in states.items():
            for m in masks:
                updated[mask & m] += count
        states = updated
    return sum(count * mask.bit_count()**t for mask, count in states.items())


@cache
def maximal(n, k):
    return comb(n, k) * sum(comb(n-k, s) * allowed(k, s, n-k-s)
                             for s in range(n-k+1))


@cache
def units(n, k):
    return sum(comb(n, z)*maximal(n-z, k) for z in range(n-k+1))


def formula(n):
    return [sum(units(n, k)*stirling(k, r) for k in range(r, n+1))
            for r in range(n+1)], [maximal(n, r) for r in range(n+1)]


def brute(n, p):
    """不用标准型和极大判据。遍历二元矩阵及相容族，以支撑包含逐对检验真扩张。"""
    m = (1 << n) - 1

    @cache
    def rows(a):
        return tuple((a >> (i*n)) & m for i in range(n))

    @cache
    def cols(a):
        return tuple(sum(((row >> j) & 1) << i for i, row in enumerate(rows(a)))
                     for j in range(n))

    def check(a, b, c):
        for row, target in zip(rows(a), rows(c)):
            for j, col in enumerate(cols(b)):
                d = (row & col).bit_count() - ((target >> j) & 1)
                if (d % p if p else d):
                    return False
        return True

    atoms = [a for a in range(1, 1 << (n*n)) if check(a, a, a)]
    families = []

    def search(chosen, tail):
        families.append(chosen)
        for i, a in enumerate(tail):
            search(chosen + (a,), [b for b in tail[i+1:] if not a & b
                                   and check(a, b, 0) and check(b, a, 0)])
    search((), atoms)
    # 一个 0-1 元在较大代数里 iff 它是若干个较大代数原子的并。
    members = []
    for family in families:
        group = {0}
        for atom in family:
            group |= {u | atom for u in group}
        members.append(group)
    counts, maxcounts = [0]*(n+1), [0]*(n+1)
    for a, group in zip(families, members):
        counts[len(a)] += 1
        is_max = not any(group < h for h in members)
        maxcounts[len(a)] += int(is_max)
        if p == 0 or p >= n:
            P = sum(a)
            full = all(x or y for x, y in zip(rows(P), cols(P)))
            simple = all(len(set(rows(atom)) - {0}) == 1 for atom in a)
            assert is_max == (full and simple)
    return counts, maxcounts


def equality_test(n):
    """F_2 上逐行枚举行投影，取每列最大的相容空间。列空间用位集编码。"""
    spaces = {frozenset([0])}
    for v in range(1, 1 << n):
        spaces |= {s | {x ^ v for x in s} for s in spaces}
    assert len(spaces) == {2: 5, 3: 16, 4: 67}[n]
    def mask(i, j, s):
        vectors = [x ^ (((x >> j) & 1) << i) for x in s]
        return sum(1 << y for y in range(1 << n)
                   if all((t & y).bit_count() % 2 == 0 for t in vectors))
    choices = [[(len(s).bit_length()-1, *(mask(i,j,s) for j in range(n)))
                for s in spaces] for i in range(n)]
    # 合并相同行维数和、相同候选列空间的前缀，保留重数。
    states = {(0,) + ((1 << (1 << n))-1,)*n: 1}
    for opts in choices:
        nxt = Counter()
        for (a, *cols), multiplicity in states.items():
            for b, *more in opts:
                key = (a+b, *(x & y for x, y in zip(cols, more)))
                nxt[key] += multiplicity
        states = nxt
    assert sum(states.values()) == len(spaces)**n
    best, pairs = 0, set()
    for a, *cols in states:
        b = sum(m.bit_count().bit_length()-1 for m in cols)
        assert a+b <= n*n
        if a*b and a+b >= best:
            if a+b > best:
                best, pairs = a+b, set()
            pairs.add((a,b))
    assert best == n*n-n+2
    print("F2, n =", n, "tuples =", len(spaces)**n, "max =", best, sorted(pairs))


def main():
    oeis = [1, 2, 8, 50, 452, 5682, 96608, 2185738, 65108492]
    table, small = [], []
    for n in range(1, 11):
        a, b = formula(n)
        total = sum(units(n, k) for k in range(n+1))
        if n < len(oeis):
            assert total == oeis[n]
        table += [(n, r, units(n, r), a[r], b[r]) for r in range(n+1)]
        print(n, total, sum(a), sum(b), a, b)
    for n, p in [(i, 0) for i in range(1, 5)] + [(2, 2), (3, 2), (3, 3), (4, 3)]:
        a, b = brute(n, p)
        if not p or p >= n:
            assert (a, b) == formula(n)
        print("brute", n, p, a, b)
        small += [(n, p, r, a[r], b[r]) for r in range(n+1)]
    for n in (2, 3, 4):
        equality_test(n)
    if "--save" in sys.argv:
        for filename, header, data in [
            ("counts.csv", "n,r,units_rank_r,algebras_dim_r,maximal_dim_r", table),
            ("brute.csv", "n,characteristic,r,algebras_dim_r,maximal_dim_r", small)
        ]:
            with (Path(__file__).resolve().parents[1]/"data"/filename).open("w", newline="", encoding="utf-8") as f:
                out = csv.writer(f)
                out.writerow(header.split(","))
                out.writerows(data)


if __name__ == "__main__":
    main()
