from math import sqrt, log
from random import Random

def interval(k, n, z=1.96):
    if not 0 <= k <= n or n <= 0:
        raise ValueError("命中数或样本量错误")
    p = k/n
    c = (p+z*z/(2*n))/(1+z*z/n)
    d = z*sqrt(p*(1-p)/n+z*z/(4*n*n))/(1+z*z/n)
    return max(0, c-d), min(1, c+d)

def score(stream, a, b):
    loss = 0
    for y in stream:
        q = a/(a+b)
        loss -= log(q if y else 1-q)
        a += y
        b += 1-y
    return loss/len(stream)

rng = Random(42)
for k,n in [(8,10), (80,100)]:
    curve = []
    for j in range(1,100):
        q = j/100
        rel = (q/0.8)**k*((1-q)/0.2)**(n-k)
        curve.append(" .:-=+*#@"[round(8*rel)])
    print("".join(curve))
    bounds = [interval(j,n) for j in range(n+1)]
    hits = 0
    for _ in range(5000):
        s = sum(rng.random()<0.8 for _ in range(n))
        low, high = bounds[s]
        hits += low <= 0.8 <= high
    print(n, tuple(round(x,3) for x in bounds[k]), hits/5000)
assert interval(10,10)[0] < 1
ys = [1,1,0,1,1,1,0,1,1,1]
assert abs(score([1,1],2,2)+log(0.5*0.6)/2) < 1e-12
print(round(score(ys,2,2),4), round(score(ys,20,20),4))
