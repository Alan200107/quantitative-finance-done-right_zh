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
if path.exists():
    with path.open(encoding="utf-8") as f:
        test = list(csv.DictReader(f))
    def loss(model):
        return mean((float(r[model])-int(r["win"]))**2 for r in test)
    delta = loss("tree") - loss("additive")
    print(len(test), round(delta, 4))
