from math import isclose
from statistics import mean

def review(wins, cutoff):
    batch = [(i+6, int(i < wins)) for i in range(50)]
    labels = [y for ready, y in batch if ready <= cutoff]
    if len(labels) < 50:
        return None
    score = mean((0.9-y)**2 for y in labels)
    net = mean(9*y-6 for y in labels)
    stop = 0.9-mean(labels) >= 0.25 and net < 0
    return score, net*len(labels)/100, stop

assert review(25, 54) is None
before, after = review(40, 55), review(25, 55)
assert isclose(before[0], 0.17) and isclose(after[0], 0.41)
assert before[1:] == (0.6, False)
assert after[1:] == (-0.75, True)
for score, net, stop in (before, after):
    print(round(score, 2), net, stop)
