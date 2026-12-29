from math import exp, isclose
from random import Random

def cdf_terms(q, rate, t):
    if type(q) is not int or q < 0 or rate < 0 or t < 0:
        raise ValueError("参数越界")
    mu = rate * t
    term = exp(-mu)
    for j in range(q+1):
        yield term
        term *= mu / (j+1)

def fill(q, rate, t):
    return 1 - sum(cdf_terms(q, rate, t))

def capped_count(u, q, rate, t):
    total = 0
    for j, prob in enumerate(cdf_terms(q, rate, t)):
        total += prob
        if u < total:
            return j
    return q+1  # 至少 q+1 笔

assert fill(2, 2, 0) == 0
assert isclose(fill(0, 2, 1), 1-exp(-2))
assert isclose(fill(2, 2, 1)-fill(3, 2, 1), exp(-2)*8/6)
a, b = Random(42), Random(43)
n = 30000
by_time = by_count = 0
for _ in range(n):
    by_time += sum(a.expovariate(2) for _ in range(3)) <= 1
    by_count += capped_count(b.random(), 2, 2, 1) >= 3
p = fill(2, 2, 1)
print(round(p, 4), round(by_time/n, 4), round(by_count/n, 4))
assert max(abs(by_time/n-p), abs(by_count/n-p)) < 0.015
