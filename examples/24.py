from statistics import mean
from math import isclose

def keyed(rows):
    result = {}
    for day, value in rows:
        if day in result:
            raise ValueError("日期重复")
        result[day] = value
    return result

def audit(gross_rows, extra_rows, factor=1):
    g, c = keyed(gross_rows), keyed(extra_rows)
    if not g or g.keys() != c.keys():
        raise ValueError("缺少可配对的日期")
    paired = [g[t] - factor*c[t] for t in sorted(g)]
    check = (sum(g.values()) - factor*sum(c.values())) / len(g)
    assert isclose(mean(paired), check, abs_tol=1e-10)
    return paired, check

gross = [(1, 3), (2, -1), (3, 2), (4, 0)]
cost = [(3, 2), (4, 1), (1, 1), (2, 1)]
assert audit(gross, cost) == ([2, -2, 0, -1], -0.25)
assert audit(gross, cost, 2)[1] == -1.5
for bad in (cost[1:], cost + [cost[0]]):
    try:
        audit(gross, bad)
    except ValueError:
        continue
    raise AssertionError("未拒绝不完整或重复的账本")
print(audit(gross, cost))
