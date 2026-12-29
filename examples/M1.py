from itertools import product
from statistics import mean
from math import isclose

rows = [((1, a, b, a*b), 2*a*b)
        for a, b in product((-1, 1), repeat=2)]

def mse(k, lam):
    beta = [sum(x[j]*y for x, y in rows)/(4+(lam if j else 0))
            for j in range(k)]
    return mean((y-sum(t*w for t, w in zip(x, beta)))**2
                for x, y in rows)

assert mse(3, 0) == mse(3, 4) == 4
assert mse(4, 0) == 0 and mse(4, 4) == 1
for j in (1, 2):
    for sign in (-1, 1):
        assert mean(y for x, y in rows if x[j] == sign) == 0
net = [g-2*t for g, t in [(1.2, .2), (1.8, .6)]]
assert isclose(net[1]-net[0], -.2)
print(mse(3, 0), mse(4, 0), mse(4, 4), round(net[1]-net[0], 2))
