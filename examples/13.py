from statistics import mean
from math import isclose

x, y, group = [3, 1, -1, -3], [1, 3, -3, -1], [1, 1, 2, 2]

def dot(a, b):
    return sum(i*j for i, j in zip(a, b))

def within(v):
    m = {g: mean(t for t, k in zip(v, group) if k == g) for g in set(group)}
    return [t - m[k] for t, k in zip(v, group)]

def slope(a, b):
    return dot(a, b)/dot(a, a) if dot(a, a) else None

def ols(columns, response):
    n = len(columns)
    A = [[dot(a, b) for b in columns] + [dot(a, response)] for a in columns]
    for k in range(n):
        p = max(range(k, n), key=lambda j: abs(A[j][k]))
        A[p], A[k] = A[k], A[p]
        pivot = A[k][k]
        if abs(pivot) < 1e-12:
            raise ValueError("列不满秩")
        A[k] = [v/pivot for v in A[k]]
        for j in range(n):
            if j != k:
                scale = A[j][k]
                A[j] = [a - scale*b for a, b in zip(A[j], A[k])]
    return [row[-1] for row in A]

ones = [1]*4
a, raw = ols([ones, x], y)
adjusted = ols([ones, [0, 0, 1, 1], x], y)[-1]
assert mean(x) == mean(y) == 0
assert isclose(raw, slope(x, y)) and isclose(raw, 0.6)
assert isclose(adjusted, slope(within(x), within(y)))
assert slope(within([2, 2, -2, -2]), within(y)) is None
print(raw, adjusted, slope(x, within(y)))  # 0.6, -1.0, -0.2
