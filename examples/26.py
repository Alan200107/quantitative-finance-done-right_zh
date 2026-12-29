from statistics import mean
from math import isclose

def sample(wins_a):
    return [(key, p, int(i < wins), i+6)
            for key, p, wins in [("A", 0.9, wins_a), ("B", 0.6, 20)]
            for i in range(50)]

def review(rows, cutoff):
    a = [(p, y) for key, p, y, ready in rows
         if key == "A" and ready <= cutoff]
    if len(a) < 50:
        return None
    if len(a) != 50:
        raise ValueError("请传入一个预先固定的批次")
    freq = mean(y for p, y in a)
    gap = mean(p for p, y in a) - freq
    brier = mean((p-y)**2 for p, y in a)
    net = mean(9*y-6 for p, y in a)
    return brier, net, net*len(a)/len(rows), gap >= 0.25 and net < 0

normal, stress = sample(40), sample(25)
assert review(stress, 54) is None
good, bad = review(normal, 55), review(stress, 55)
assert isclose(good[0], 0.17) and isclose(bad[0], 0.41)
assert good[2:] == (0.6, False)
assert bad[2:] == (-0.75, True)
print(good, bad)
