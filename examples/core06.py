from statistics import mean
from math import isclose

def evaluate(s):
    squares, rows, h = [], [], 2.0
    for t in range(1, len(s)):
        last = s[t-1]
        mu = 0.75*last
        ready = len(squares) >= 3
        if ready:
            roll = mean(squares[-3:])
            forecast = (last, mu, roll, h)

        # 从这里才允许读取本期观测
        y = s[t]
        z = (y-mu)**2
        if ready:
            losses = ((y-last)**2, z, (z-roll)**2, (z-h)**2)
            rows.append((t, forecast, (y, z), losses))
        squares.append(z)
        h = 0.2 + 0.1*z + 0.8*h
    return rows

s = [8]
for e in [1, -1, 1, -1, 1, -4, 4, -4, 4, 1]:
    s.append(0.75*s[-1]+e)
rows = evaluate(s)
assert [r[0] for r in rows] == list(range(4, 11))
assert rows[2][1][2] == 1 and rows[3][1][2] == 6
assert isclose(rows[2][1][3], 1.66384)
assert rows[2][3][2] == 225
changed = evaluate(s[:6]+[1000]*(len(s)-6))
assert rows[:2] == changed[:2] and rows[2][1] == changed[2][1]
print("期号 前值 均值预测 滚动方差 递推方差 实际价差 残差平方 四项损失")
for t, forecast, actual, losses in rows:
    print(t, *(round(v, 3) for v in forecast+actual+losses))
scores = [round(mean(r[3][j] for r in rows), 2) for j in range(4)]
assert scores == [12.64, 9.57, 82.14, 92.80]
print(scores)
