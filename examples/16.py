from random import Random
from statistics import mean, correlation
from math import isclose

rng = Random(16)
amp, r = rng.choice([1, 4]), []
for _ in range(4000):
    if rng.random() < 0.1:
        amp = 5-amp
    r.append(amp*rng.choice([-1, 1]))
for name, s in [("收益", r), ("平方", [x*x for x in r])]:
    ac = [correlation(s[k:], s[:-k]) for k in range(1, 7)]
    print(name, [round(v, 2) for v in ac])

def update(h, z):
    return 0.2 + 0.1*z + 0.8*h

assert isclose(update(2, 16), 3.4)
assert isclose(update(2, 2), 2)
path = [1, -1, 1, -1, 1, -4, 4, -4, 4, 1]
squares, h, rows = [], 2, []
for day, x in enumerate(path, 1):
    if len(squares) >= 3:
        forecast = [8.5, mean(squares[-3:]), h]
        loss = [(x*x-v)**2 for v in forecast]
        rows.append((day, forecast, loss))
        print(day, [round(v, 2) for v in forecast], [round(v, 2) for v in loss])
    squares.append(x*x)
    h = update(h, x*x)

assert rows[2][1][1] == 1 and rows[3][1][1] == 6
for label, subset in [("突变前", rows[:2]), ("突变日", rows[2:3]),
                      ("突变后", rows[3:]), ("全部", rows)]:
    print(label, [round(mean(s[j] for _, _, s in subset), 2) for j in range(3)])
