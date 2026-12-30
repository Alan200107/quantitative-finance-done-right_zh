from itertools import product
from statistics import NormalDist
from random import Random
from math import ceil, sqrt

configs = list(product([5, 10, 20, 40, 60],
                       ["raw", "winsor", "trim", "rank"],
                       [5, 10, 15, 20, 25]))
m = len(configs)
assert m == len(set(configs)) == 100
normal = NormalDist()
single = normal.inv_cdf(0.95)
adjusted = normal.inv_cdf(1 - 0.05/m)
print(round(1 - 0.95**m, 4), 0.05/m)  # 0.9941, 0.0005

def contest(rho, repeats=3000):
    if not 0 <= rho <= 1 or type(repeats) is not int or repeats < 1:
        raise ValueError("相关系数须在 [0, 1] 内，模拟次数须为正整数")
    rng = Random(12)
    a, b = sqrt(rho), sqrt(1-rho)
    maxima = []
    for _ in range(repeats):
        common = rng.gauss(0, 1)
        scores = [a*common + b*rng.gauss(0, 1) for _ in configs]
        maxima.append(max(scores))
    maxima.sort()
    return (sum(v > single for v in maxima)/repeats,
            sum(v > adjusted for v in maxima)/repeats,
            maxima[ceil(0.95*repeats)-1])

for rho in (0, 0.5, 1):
    raw, corrected, cutoff = contest(rho)
    if rho in (0, 1):
        expected = 1 - 0.95**m if rho == 0 else 0.05
        assert abs(raw - expected) < 0.03
    print(rho, "单项门槛误报", round(raw, 3),
          "校正后", round(corrected, 3), "最大值分位数", round(cutoff, 2))
