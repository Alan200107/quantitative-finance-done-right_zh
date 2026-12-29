import csv
from itertools import product
from pathlib import Path
from statistics import mean

rows = [((1, a, b, a*b), 2*a*b)
        for a, b in product((-1, 1), repeat=2)]

def mse(k, lam):
    beta = [sum(x[j]*y for x, y in rows)/(4+(lam if j else 0))
            for j in range(k)]
    return mean((y-sum(t*w for t, w in zip(x, beta)))**2
                for x, y in rows)

assert mse(3, 0) == mse(3, 4) == 4
assert mse(4, 0) == 0 and mse(4, 4) == 1
print(mse(3, 0), mse(4, 0), mse(4, 4))

path = Path("results_C/predictions.csv")
if __name__ == "__main__" and path.exists():
    with path.open(encoding="utf-8") as f:
        test = list(csv.DictReader(f))
    expected = {(d, a) for d in range(811, 1107, 5) for a in "ABCD"}
    if len(test) != len(expected) or {(int(r["day"]), r["asset"]) for r in test} != expected:
        raise ValueError("日期或证券缺失、重复，检查原始机会表")
    if any(r["win"] not in ("0", "1") for r in test):
        raise ValueError("全体机会都要有成熟的 0/1 标签")
    def loss(model):
        if not all(0 <= float(r[model]) <= 1 for r in test):
            raise ValueError("概率须在 0 到 1 之间")
        return mean((float(r[model])-int(r["win"]))**2 for r in test)
    delta = loss("tree") - loss("additive")
    print(len(test), round(delta, 4))
