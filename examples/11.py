from random import Random
from statistics import mean, stdev
from math import sqrt, isclose

def windows(x, h):
    if not 1 <= h <= len(x):
        raise ValueError("窗口长度错误")
    return [sum(x[i:i+h]) for i in range(len(x)-h+1)]

def se(n, h, sigma):
    counts = [min(j, n-1) - max(0, j-h+1) + 1 for j in range(n+h-1)]
    v = sum(c*c for c in counts)
    assert v == n*h + 2*sum((n-k)*(h-k) for k in range(1, min(h, n)))
    return sigma*sqrt(v)/n

assert windows([2, -1, 3, 0, -2, 4, 1], 5) == [2, 4, 6]
assert isclose(se(100, 1, 10), 1)
rng = Random(42)
y = windows([round(rng.gauss(1, 10), 8) for _ in range(104)], 5)
naive, fixed = sqrt(5), se(100, 5, 10)
assert isclose((fixed/naive)**2, 4.92)
for s in (naive, fixed):
    print([round(v, 2) for v in (mean(y), s, mean(y)-1.96*s, mean(y)+1.96*s)])

hits = [0, 0, 0]
for _ in range(2000):
    z = windows([rng.gauss(1, 10) for _ in range(104)], 5)
    for j, (avg, s) in enumerate([(mean(z), naive), (mean(z), fixed),
                                   (mean(z[::5]), 5)]):
        hits[j] += abs(avg - 5) <= 1.96*s
print("覆盖率", [v/2000 for v in hits])

def draw(block):
    sample = []
    while len(sample) < len(y):
        i = rng.randrange(len(y))
        sample.extend(y[(i+j) % len(y)] for j in range(block))
    return mean(sample[:len(y)])

for block in [1, 5, 10, 20]:
    print("块长", block, "重抽标准误", round(stdev(draw(block) for _ in range(400)), 2))
