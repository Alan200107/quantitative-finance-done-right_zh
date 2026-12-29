from fractions import Fraction
from math import isclose, isfinite, sqrt

def allocation(a, b, c, cap_a=1, cap_b=1, old=0.5):
    inputs = a, b, c, cap_a, cap_b, old
    if not all(map(isfinite, inputs)):
        raise ValueError("方差、协方差与权重必须有限")
    a, b, c, cap_a, cap_b, old = (Fraction(str(x)) for x in inputs)
    if min(a, b) < 0 or c*c > a*b:
        raise ValueError("协方差矩阵无效")
    lo, hi = max(0, 1-cap_b), min(1, cap_a)
    if lo > hi:
        raise ValueError("上限与全额投资冲突")
    d = a+b-2*c
    w = (b-c)/d if d > 0 else old
    w = min(hi, max(lo, w))
    v = a*w*w + b*(1-w)**2 + 2*c*w*(1-w)
    return float(w), sqrt(v)

assert allocation(1, 4, 0)[0] == 0.8
assert allocation(1, 4, 0, 0.3, 0.7)[0] == 0.3
assert allocation(1, 1, 1, old=0.4)[0] == 0.4
w, sd = allocation(1, 4, 0, 0.6)
assert w == 0.6 and isclose(sd, 1)
print(w, sd)
for c in [0.9999, 0.9*0.9999]:
    new, _ = allocation(1.0001, 1, c)
    print(f"A 权重 {new:.2%}  买卖合计 {2*abs(new-0.5):.2%}")

try:
    allocation(1, 4, 0, 0.6, 0.3)
except ValueError as e:
    print(e)
else:
    raise AssertionError("放过了不可行约束")

def exposures(w):
    by_sector = {g: sum(v for a, v in w.items() if a[0] == g)
                 for g in "ABCD"}
    assert abs(sum(w.values())) < 1e-10
    assert sum(map(abs, w.values())) <= 2 + 1e-10
    return by_sector

common = {"A0": -0.25, "A1": 0.25, "B0": 0.25,
          "B2": -0.25, "C4": -0.25, "D1": 0.25}
sector = exposures({**common, "C2": 0.25, "D0": -0.25})
market = exposures({**common, "A3": 0.25, "A2": -0.25})
assert all(v == 0 for v in sector.values())
assert market == {"A": 0, "B": 0, "C": -0.25, "D": 0.25}
print(sector, market)
