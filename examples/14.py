from statistics import mean, pstdev
from random import Random
from math import sqrt

rng = Random(14)
rows = []
for _ in range(120):
    u, v = rng.gauss(0, 10), rng.gauss(0, 1)
    rows.append((u+v, u-v, v+rng.gauss(0, 0.1)))

def loss(train, test, alpha, keep):
    a, b, y = zip(*train)
    ma, mb, my = mean(a), mean(b), mean(y)
    sa, sb = pstdev(a), pstdev(b)
    if min(sa, sb) == 0:
        raise ValueError("常数列")
    def project(row, sign):
        x1, x2, _ = row
        return ((x1-ma)/sa + sign*(x2-mb)/sb)/sqrt(2)
    components = []
    for sign in (1, -1):
        z = [project(r, sign) for r in train]
        energy = sum(t*t for t in z)
        denom = energy + len(z)*alpha
        coef = sum(t*(v-my) for t, v in zip(z, y))/denom if denom else 0
        components.append((energy, sign, coef))
    chosen = sorted(components, reverse=True)[:keep]
    def predict(r):
        return my + sum(c*project(r, s) for _, s, c in chosen)
    return mean((predict(r)-r[2])**2 for r in test)

options = [(0, 2), (0.01, 2), (1, 2), (0, 1)]
scores = {}
for opt in options:
    scores[opt] = mean(loss(rows[:t], rows[t:t+20], *opt) for t in (60, 80))
    print(opt, round(scores[opt], 4))
assert scores[0, 2] < scores[0, 1]
winner = min(scores, key=scores.get)
print("冻结后损失", round(loss(rows[:100], rows[100:], *winner), 4))
