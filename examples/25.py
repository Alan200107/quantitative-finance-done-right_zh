from itertools import product
from statistics import mean

rows = [(a, b, 2*a*b) for a, b in product((-1, 1), repeat=2)]

def sse(subset):
    m = mean(r[2] for r in subset)
    return sum((r[2]-m)**2 for r in subset)

def gain(j):
    children = [[r for r in rows if r[j] == s] for s in (-1, 1)]
    return sse(rows) - sum(sse(child) for child in children)

def features(a, b):
    return (1, a, b, a*b)

beta = [mean(features(a, b)[k]*y for a, b, y in rows)
        for k in range(4)]
assert beta == [0, 0, 0, 2]
leaf = {(a, b): mean(y for u, v, y in rows if (u, v) == (a, b))
        for a, b in product((-1, 1), repeat=2)}

def predict(a, b, k):
    return sum(w*x for w, x in zip(beta[:k], features(a, b)))

def mse(k):
    return mean((y-predict(a, b, k))**2 for a, b, y in rows)

assert all(leaf[a, b] == predict(a, b, 4) for a, b, y in rows)
assert (gain(0), gain(1)) == (0, 0)
assert (mse(3), mse(4)) == (4, 0)
print(mse(3), mse(4), gain(0), gain(1))
