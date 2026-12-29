from math import isclose
from statistics import mean, correlation

x, y = [3, 1, -1, -3], [1, 3, -3, -1]
sector, market = [1, 1, 2, 2], [0]*4

def ranks(v):
    # 四行样本直接数有几个更小、几个相等
    return [sum(b < a for b in v) + (v.count(a)+1)/2 for a in v]

def ic(a, b):
    if min(len(set(a)), len(set(b))) < 2:
        return None
    return correlation(ranks(a), ranks(b))

def evaluate(scores, returns, group):
    groups = set(group)
    w = [0.0]*len(group)
    xy = xx = 0
    for g in groups:
        ids = [i for i, k in enumerate(group) if k == g]
        ids.sort(key=lambda i: (scores[i], i))
        lo, hi = ids[0], ids[-1]
        if scores[lo] == scores[hi]:
            continue
        w[hi], w[lo] = 1/len(groups), -1/len(groups)
        mx = mean(scores[i] for i in ids)
        my = mean(returns[i] for i in ids)
        for i in ids:
            dx = scores[i]-mx
            xx += dx*dx
            xy += dx*(returns[i]-my)
    pnl = sum(a*b for a, b in zip(w, returns))
    return (xy/xx if xx else None), w, pnl

assert ranks([1, 1, 3]) == [1.5, 1.5, 3]
assert ic([1, 1], [2, 3]) is None
assert isclose(ic(x, y), 0.6)
assert evaluate(x, y, market) == (0.6, [1, 0, 0, -1], 2)
assert evaluate(x, y, sector) == (-1, [.5, -.5, .5, -.5], -2)
assert evaluate([2, 2, -2, -2], y, sector)[0] is None
doubled = [2*r for r in y]
assert isclose(ic(x, doubled), ic(x, y))
assert evaluate(x, doubled, market)[::2] == (1.2, 4)
assert evaluate(x, doubled, sector)[::2] == (-2, -4)
print(evaluate(x, y, sector))
