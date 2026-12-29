from math import isclose, sqrt
from random import Random
from statistics import mean, stdev

a = dict(enumerate([2, 4, 6, 8], 1))
b = {4: 5, 3: 7, 2: 3, 1: 1}
assert a.keys() == b.keys()
diff = [a[t] - b[t] for t in sorted(a)]
assert diff == [1, 1, -1, 3]
print(mean(diff), round(stdev(diff) / sqrt(len(diff)), 3))

def audit(days, h, sigma):
    if not 1 <= h <= len(days):
        raise ValueError("检查窗口长度")
    n = len(days) - h + 1
    y = [sum(days[i:i+h]) for i in range(n)]
    c = [min(j, n-1) - max(0, j-h+1) + 1 for j in range(len(days))]
    ss = sum(k*k for k in c)
    assert ss == n*h + 2*sum((n-k)*(h-k) for k in range(1, min(n,h)))
    return mean(y), sigma*sqrt(h/n), sigma*sqrt(ss)/n

assert audit([2,-1,3,0,-2,4,1], 5, 1)[0] == 4
rng = Random(42)
days = [round(rng.gauss(1, 10), 8) for _ in range(104)]
m, naive, fixed = audit(days, 5, 10)
assert isclose((fixed/naive)**2, 4.92)
_, x, y = audit(days, 1, 10)
assert isclose(x, y)
for se in [naive, fixed]:
    print([round(v, 2) for v in (m, se, m-1.96*se, m+1.96*se)])
