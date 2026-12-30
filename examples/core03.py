from math import isclose, isfinite
from statistics import mean, correlation

ids, x = "甲乙丙丁", [3, 1, -1, -3]
realized = {"乙": 3, "甲": 1, "丁": -1, "丙": -3}
assert set(ids) == realized.keys()
y = [realized[k] for k in ids]
sector, market = [1, 1, 2, 2], [0]*4

def ranks(v):
    return [sum(b < a for b in v) + (v.count(a)+1)/2 for a in v]

def check_pairs(a, b):
    if len(a) != len(b) or any(v is None or not isfinite(v) for col in (a, b) for v in col):
        raise ValueError("得分和收益必须等长、完整且有限")

def ic(a, b):
    check_pairs(a, b)
    if min(len(set(a)), len(set(b))) < 2:
        return None
    return correlation(ranks(a), ranks(b))

def evaluate(asset_ids, scores, returns, group):
    check_pairs(scores, returns)
    for col in (asset_ids, group):
        for key in col:
            valid = bool(key.strip()) if isinstance(key, str) else key is not None and isfinite(key)
            if not valid:
                raise ValueError("证券和行业编号不能缺失或为空白")
    if not len(asset_ids) == len(set(asset_ids)) == len(scores) == len(group):
        raise ValueError("每只证券恰好一行，行业和得分须对齐")
    buckets = {}
    for i, g in enumerate(group):
        buckets.setdefault(g, []).append(i)
    groups = [idx for idx in buckets.values() if len(idx) >= 2]
    w = [0.0]*len(group)
    xy = xx = 0
    for ids in groups:
        ids.sort(key=lambda i: (scores[i], asset_ids[i]))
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
assert isclose(ic(x, list(realized.values())), 1)  # 故意错配
assert isclose(ic(x, y), 0.6)
assert isclose(ic([1,3,2,4,5], [5,1,2,4,3]), -0.2)
assert evaluate(ids, x, y, market) == (0.6, [1, 0, 0, -1], 2)
assert evaluate(ids, x, y, sector) == (-1, [.5, -.5, .5, -.5], -2)
assert evaluate(ids, [2, 2, -2, -2], y, sector)[0] is None
assert evaluate("ABC", [1, 2, 3], [0, 2, 2], [1, 1, 2])[1] == [-1, 1, 0]
assert evaluate("ABCD", [1, 2, 3, 3], y, sector)[1] == [-.5, .5, 0, 0]
assert evaluate("BADC", [1, 1, 3, 3], y, market)[1] == [0, -1, 1, 0]
doubled = [2*r for r in y]
assert isclose(ic(x, doubled), ic(x, y))
assert evaluate(ids, x, doubled, market)[::2] == (1.2, 4)
assert (sum(y[:2])-sum(y[2:]))/2 == 4  # 得分已降序，取两对
print(evaluate(ids, x, y, sector))
