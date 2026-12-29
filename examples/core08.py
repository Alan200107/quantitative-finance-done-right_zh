from math import isclose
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
    returns = [b/a-1 for a, b in zip(nav, nav[1:])]
    peak, worst = nav[0], 0
    for x in nav[1:]:
        peak = max(peak, x)
        worst = max(worst, 1-x/peak)
    sd = stdev(returns)
    return worst, mean(returns)/sd if sd else None

assert isclose(report([100, 80, 90])[0], 0.20)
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
