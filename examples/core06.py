from statistics import mean
from math import isclose

def evaluate(s):
    squares, rows, h = [], [], 2.0
    for t in range(1, len(s)):
        mu = 0.75*s[t-1]
        if len(squares) >= 3:
            roll = mean(squares[-3:])
            forecast = (mu, roll, h)
        z = (s[t]-mu)**2
        if len(squares) >= 3:
            losses = ((s[t]-s[t-1])**2, z, (z-roll)**2, (z-h)**2)
            rows.append((t, forecast, losses))
        squares.append(z)
        h = 0.2 + 0.1*z + 0.8*h
    return rows

s = [8]
for e in [1, -1, 1, -1, 1, -4, 4, -4, 4, 1]:
    s.append(0.75*s[-1]+e)
rows = evaluate(s)
assert rows[2][0] == 6
assert rows[2][1][1] == 1 and rows[3][1][1] == 6
assert isclose(rows[2][1][2], 1.66384)
changed = evaluate(s[:-1]+[1000])
assert rows[:-1] == changed[:-1] and rows[-1][1] == changed[-1][1]
print([round(mean(r[2][j] for r in rows), 2) for j in range(4)])
