from math import prod

def audit(gross, active, cost=1):
    if not gross or len(gross) != len(active):
        raise ValueError("需要等长的非空记录")
    if any(a not in (0, 1) for a in active):
        raise ValueError("执行标记应为 0 或 1")
    net = [a * (y - cost) for y, a in zip(gross, active)]
    n = sum(active)
    total = sum(net)
    return total, total / n if n else None, total / len(net)

gross = [4]*40 + [-5]*10 + [4]*20 + [-5]*30
full = audit(gross, [1]*100)
half = audit(gross, [1]*50 + [0]*50)
assert sum(gross)/len(gross) == 0.4
assert full == (-60, -0.6, -0.6)
assert half == (60, 1.2, 0.6)
assert audit(gross, [0]*100) == (0, None, 0)
print(full, half)
print(round(100 * prod(1+r for r in [0.1, -0.1]), 2))
