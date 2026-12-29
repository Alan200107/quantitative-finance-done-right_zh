from math import sqrt, isclose
from statistics import mean, variance, stdev
from random import Random

def cov(a, b):
    if len(a) != len(b) or len(a) < 2:
        raise ValueError("日期需对齐且至少两日")
    x, y = mean(a), mean(b)
    return sum((u-x)*(v-y) for u, v in zip(a,b))/(len(a)-1)

assets = [[1, -1, 0], [1, 0, -1]]
w = [0.5, 0.5]
matrix = [[cov(a,b) for b in assets] for a in assets]
risk2 = sum(u*v*c for u,row in zip(w,matrix)
            for v,c in zip(w,row))
pnl = [sum(u*r for u,r in zip(w,day)) for day in zip(*assets)]
assert isclose(risk2, 0.75) and isclose(risk2, variance(pnl))

def vol(n, rho):
    if n < 1 or rho > 1 or 1+(n-1)*rho < 0:
        raise ValueError("不合法的等相关模型")
    return 0.02 * sqrt(rho+(1-rho)/n)

rng = Random(42)
n = 100
pairs = [(rng.gauss(0,1), mean(rng.gauss(0,1) for _ in range(n)))
         for _ in range(2500)]
for rho in (0, 0.2):
    sample = [0.02*(sqrt(rho)*f+sqrt(1-rho)*e) for f,e in pairs]
    print(f"{rho:.1f}  理论 {vol(n,rho):.3%}  模拟 {stdev(sample):.3%}")
    assert isclose(stdev(sample), vol(n,rho), rel_tol=0.08)
