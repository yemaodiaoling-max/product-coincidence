"""Check the component-label maps combinatorially, not by ideal decomposition."""
from collections import Counter
from itertools import permutations, product
from pathlib import Path
import csv

P = ("principal", 0)
I = range(3)
orders = list(permutations(I))

def description(mask):
    cells = [(i,j) for i,j in product(I,repeat=2) if mask >> (3*i+j) & 1]
    intact = {side:sum(1<<v for v in I if all(edge[k]!=v for edge in cells))
              for k,side in enumerate(("row","column"))}
    survive = {p for p in orders if all(p.index(i)<p.index(j) for i,j in cells)}
    labels = {P} | {("order",p) for p in survive}
    labels.update((s,z) for s,x in intact.items() for z in range(1,8) if not z & ~x)
    return intact, survive, labels

systems = [description(m) for m in range(512)]

def send(source, target):
    side, value = source
    intact, live, _ = systems[target]
    if side in intact:
        kept = value & intact[side]
        return (side, kept) if kept else P
    return source if value in live else P

def check():
    path = Path(__file__).resolve().parents[1] / "data" / "deletion-3.csv"
    with path.open(encoding="utf8") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == len(systems) == 512
    pairs = 0
    for d,(old, before, labels) in enumerate(systems):
        assert int(rows[d]["mask"]) == d
        assert len(labels) == int(rows[d]["affine_components"])
        assert len(before) == int(rows[d]["orders"])
        for e,(new, after, targets) in enumerate(systems):
            if d & ~e:
                continue
            pairs += 1
            a,b = ((old[s] & ~new[s]).bit_count() for s in ("row","column"))
            counts = Counter(send(x,e) for x in labels)
            assert set(counts) == targets
            size = {"principal":2**a+2**b-1+len(before)-len(after),
                    "row":2**a, "column":2**b, "order":1}
            assert all(counts[t]==size[t[0]] for t in targets)
            assert all(send(send(x,d),e)==send(x,e) for x in systems[0][2])
    assert pairs == 3**9
    print(f"All {pairs} nested pairs passed the label, fiber and composition checks.")

if __name__ == "__main__":
    check()
