from math import isclose
from statistics import mean

groups = {"A": [4]*40 + [-5]*10, "B": [4]*20 + [-5]*30}
rows = [(g, y) for g, ys in groups.items() for y in ys]
m = {g: mean(ys) for g, ys in groups.items()}
base = mean(y for g, y in rows)
before = mean((y-base)**2 for g, y in rows)
after = mean((y-m[g])**2 for g, y in rows)
assert isclose(before-after, 3.24)

def audit(allowed, cost):
    net = [y-cost for g, y in rows if g in allowed]
    return sum(net), mean(net) if net else None, sum(net)/len(rows)

assert audit({"A", "B"}, 1) == (-60, -0.6, -0.6)
assert audit({"B"}, 1) == (-120, -2.4, -1.2)
for cost in (1, 2.2, 3):
    allowed = {g for g in groups if m[g] > cost}
    result = audit(allowed, cost)
    assert result == ((60, 1.2, 0.6) if cost == 1 else (0, None, 0))
    print(cost, result)
