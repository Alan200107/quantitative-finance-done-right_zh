from math import isclose
from decimal import Decimal as D

def ledger(before, target, nav, rate, gross):
    if len(before) != len(target) or nav <= 0:
        raise ValueError("资产未对齐或净值无效")
    amounts = [(b-a)*nav for a, b in zip(before, target)]
    turnover = sum(abs(q) for q in amounts) / nav
    fees = [abs(q)*rate/10000 for q in amounts]
    net = gross - sum(fees)*10000/nav
    assert net == gross - rate*turnover
    return amounts, turnover, fees, net

old, new = [D("0.6"), D("0.4")], [D("0.4"), D("0.6")]
for k in ("0", "2.5", "5"):
    amounts, t, fees, net = ledger(old, new, D(1000000), D(k), D("0.8"))
    print(k, t, sum(fees), net)
    assert t == D("0.4")
assert ledger(old, new, D(1000000), D("2"), D("0.8"))[-1] == 0

def capacity(nav):
    p = [0.2*nav/d for d in (5000000, 2000000)]
    if max(p) > 0.1:
        return None
    return sum(0.2*100*u*u for u in p)

assert isclose(capacity(1000000), 0.232)
assert capacity(1500000) is None
