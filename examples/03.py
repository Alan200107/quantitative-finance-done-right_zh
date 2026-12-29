from statistics import mean
from math import isclose

groups = {"A": [4]*40 + [-5]*10, "B": [4]*20 + [-5]*30}
rows = [(g, y) for g, ys in groups.items() for y in ys]
m = {g: mean(ys) for g, ys in groups.items()}
base = mean(y for g, y in rows)
old = mean((y-base)**2 for g, y in rows)
new = mean((y-m[g])**2 for g, y in rows)
assert isclose(old-new, 3.24)
assert isclose(old-new, mean((m[g]-base)**2 for g, y in rows))

def payoff(allowed, c):
    return mean((y-c) if g in allowed else 0 for g, y in rows)

print([payoff(groupset, 1) for groupset in ("AB", "A", "B", "")])
for price, expected in [(1, 0.6), (2.2, 0), (3, 0)]:
    use = {g for g in groups if m[g] > price}
    assert isclose(payoff(use, price), expected)
