from random import Random
from statistics import mean, correlation
from itertools import accumulate

rng = Random(15)
def noise(n):
    return [rng.gauss(0, 1) for _ in range(n)]

def ar(phi, e, start=8):
    s = [start]
    for z in e:
        s.append(phi*s[-1]+z)
    return s

def acf(x):
    center = mean(x)
    a = [v-center for v in x]
    den = sum(v*v for v in a)
    return [round(sum(u*v for u, v in zip(a, a[k:]))/den, 2) for k in (1, 2, 3)]

def spark(x):
    lo, hi = min(x), max(x)
    return "".join("▁▂▃▄▅▆▇█"[round(7*(v-lo)/(hi-lo))] for v in x)

assert ar(0.75, [2, -1, 0, 1]) == [8, 8, 5, 3.75, 3.8125]
e = noise(600)
for phi in (0.75, 1, -0.75):
    s = ar(phi, e)
    diff = [v-u for u, v in zip(s, s[1:])]
    err = [v-phi*u for u, v in zip(s, s[1:])]
    print(phi, spark(s[:36]), acf(s), acf(diff), acf(err))

def walk(n):
    return list(accumulate(noise(n)))

r2 = [correlation(walk(150), walk(150))**2 for _ in range(300)]
print("独立路径中拟合度超过一半的次数", sum(v > 0.5 for v in r2))

b = walk(300)
spread = ar(0.75, noise(399), 0)[100:]
a = [3+(1.5 if i < 150 else 1.8)*v+spread[i] for i, v in enumerate(b)]
ma, mb = mean(a[:150]), mean(b[:150])
slope = sum((u-ma)*(v-mb) for u, v in zip(a[:150], b[:150]))
slope /= sum((v-mb)**2 for v in b[:150])
resid = [u-ma-slope*(v-mb) for u, v in zip(a, b)]
print("训练斜率", round(slope, 3), "前后残差均值",
      round(mean(resid[:150]), 3), round(mean(resid[150:]), 3))
