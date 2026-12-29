from random import Random
from statistics import mean, stdev
from math import sqrt, isclose

def compare(a, b):
    def index(rows):
        result = {}
        for day, x in rows:
            if day in result:
                raise ValueError(f"重复日期 {day}")
            result[day] = x
        return result
    x, y = index(a), index(b)
    dates = sorted(x.keys() & y.keys())
    if len(dates) < 2:
        raise ValueError("共同日期不足")
    d = [x[t] - y[t] for t in dates]
    return d, stdev(d)/sqrt(len(d)), sorted(x.keys()-y.keys()), sorted(y.keys()-x.keys())

a = list(enumerate([2, 4, 6, 8], 1))
b = list(enumerate([1, 3, 7, 5], 1))
d, se, _, _ = compare(a, reversed(b))
assert d == [1, 1, -1, 3] and isclose(se, sqrt(2/3))
assert compare(a, b[:-1])[2] == [4]
try:
    compare(a + [a[0]], b)
except ValueError:
    pass
else:
    raise AssertionError("漏掉重复日期")
print(mean(d), round(se, 3))  # 1, 0.816

rng = Random(10)
n, repeats, draws = 80, 120, 200
hits, widths = [0, 0], [0, 0]
for _ in range(repeats):
    common = [rng.choice([2, 8]) for _ in range(n)]
    x = [v + 1 + rng.choice([-1, 1]) for v in common]
    y = [v + rng.choice([-1, 1]) for v in common]
    paired, broken = [], []
    for _ in range(draws):
        idx = rng.choices(range(n), k=n)
        sx = sum(x[i] for i in idx)
        paired.append((sx - sum(y[i] for i in idx))/n)
        broken.append((sx - sum(rng.choices(y, k=n)))/n)
    for j, values in enumerate((paired, broken)):
        values.sort()
        lo, hi = values[4], values[194]
        hits[j] += lo <= 1 <= hi
        widths[j] += hi - lo
for j, label in enumerate(("配对", "打散")):
    print(label, "覆盖率", round(hits[j]/repeats, 3),
          "平均宽度", round(widths[j]/repeats, 3))
