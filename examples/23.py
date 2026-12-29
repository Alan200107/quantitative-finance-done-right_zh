from math import isclose, isfinite
from statistics import mean, stdev

def drawdown(values):
    if not values or any(not isfinite(x) or x <= 0 for x in values):
        raise ValueError("本算法要求正且有限的净值序列")
    high = values[0]
    high_at = 0
    worst = 0.0
    peak = trough = recovered = None
    for t, value in enumerate(values):
        if peak is not None and recovered is None and value >= values[peak]:
            recovered = t
        if value > high:
            high, high_at = value, t
        loss = 1 - value/high
        if loss > worst:
            worst = loss
            peak, trough, recovered = high_at, t, None
    return worst, peak, trough, recovered

def sharpe(excess):
    if len(excess) < 2:
        return None
    vol = stdev(excess)
    return mean(excess)/vol if vol else None

v = [100, 110, 88, 99, 108]
r = [0.10, -0.20, 0.125, 9/99]
account = v[0]
for change, observed in zip(r, v[1:]):
    account *= 1+change
    assert isclose(account, observed)
loss, p, t, rec = drawdown(v)
assert isclose(loss, 0.2) and (p, t, rec) == (1, 2, None)
assert drawdown(v+[110, 150])[1:] == (1, 2, 5)
assert drawdown([5, 6, 7])[1:] == (None, None, None)
assert sharpe([0.01, 0.01]) is None
print(round(loss, 4), p, t, rec, round(sharpe(r), 3))
