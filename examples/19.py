from statistics import mean
from math import exp, isclose, isfinite

def ranks(x):
    idx = sorted(range(len(x)), key=x.__getitem__)
    out = [0.0] * len(x)
    i = 0
    while i < len(x):
        j = i + 1
        while j < len(x) and x[idx[j]] == x[idx[i]]:
            j += 1
        for k in idx[i:j]:
            out[k] = (i + 1 + j) / 2
        i = j
    return out

def rank_ic(x, y):
    if len(x) != len(y) or not all(isfinite(v) for v in [*x, *y]):
        raise ValueError("先对齐资产并检查缺失值")
    if len(x) < 2:
        return None
    m = (len(x) + 1) / 2
    u, v = ([r - m for r in ranks(a)] for a in (x, y))
    den = (sum(t*t for t in u) * sum(t*t for t in v)) ** 0.5
    return sum(a*b for a, b in zip(u, v))/den if den else None

x, y = [3, 1, -1, -3], [1, 3, -3, -1]
global_spread = y[x.index(max(x))] - y[x.index(min(x))]
within = mean([y[0]-y[1], y[2]-y[3]])
assert ranks([4, 4, 1]) == [2.5, 2.5, 1]
assert rank_ic([1, 1], [2, 3]) is None
assert isclose(rank_ic(list(map(exp, x)), y), 0.6)
assert (global_spread, within) == (2, -2)
print(rank_ic(x, y), global_spread, within)
