from decimal import Decimal
from math import isclose, isfinite, ulp
from statistics import mean, stdev

before = [500000*1.2, 500000*0.8]
v = sum(before)
orders = [v*w-x for w, x in zip([0.4, 0.6], before)]
fee = sum(map(abs, orders))*2.5/10000
cash = -sum(orders)-fee
assert orders == [-200000, 200000] and fee == 100
assert cash + sum(before) + sum(orders) == v-fee
print(orders, cash, v-fee)

def report(nav):
    if len(nav) < 2 or not all(map(isfinite, nav)) or min(nav[:-1]) <= 0 or nav[-1] < 0:
        raise ValueError("至少两个有限净值，各期期初须为正，末期可归零")
    returns = [b/a-1 for a, b in zip(nav, nav[1:])]
    peak, worst = nav[0], 0
    for x in nav[1:]:
        peak = max(peak, x)
        # 按十进制净值计算，100 跌到 85 恰好触线，未超过 15%。
        loss = 1 - Decimal(str(x)) / Decimal(str(peak))
        worst = max(worst, float(loss))
    if len(returns) < 2:
        return worst, None
    sd = stdev(returns)
    # 本例用该数量级上 4 个浮点间距作为舍入容差。
    rounding = 4 * ulp(max(1.0, max(map(abs, returns))))
    return worst, mean(returns)/sd if sd > rounding else None

assert isclose(report([100, 80, 90])[0], 0.20)
assert report([100, 110, 121, 133.1]) == (0, None)
nav = [10+p for p in [90, 100, 78, 89, 98]]
dd, sr = report(nav)
assert isclose(dd, 0.2) and round(sr, 3) == 0.189
print(f"{dd:.1%}", round(sr, 3))
for path, expected in [([1,1,-1,-1], 0.19), ([1,-1,1,-1], 0.109)]:
    nav = [100]
    for sign in path:
        nav.append(nav[-1]*(1+0.1*sign))
    dd, sr = report(nav)
    assert isclose(dd, expected) and abs(sr) < 1e-12
    print(round(nav[-1], 2), f"{dd:.1%}")
