import csv
import sys
from math import isclose, isfinite, sqrt
from random import Random
from statistics import mean

def read_days(path):
    days = []
    with open(path, encoding="utf-8-sig", newline="") as f:
        header, *rows = csv.reader(f)
        if header != ["day", "pnl_bp"] or len(rows) != 104:
            raise ValueError("检查列名和记录数")
        for i, (day, pnl) in enumerate(rows, 1):
            if day != str(i) or not isfinite(float(pnl)):
                raise ValueError(f"第 {i} 条记录异常")
            days.append(float(pnl))
    return days

def audit(days, h, sigma):
    if not 1 <= h <= len(days):
        raise ValueError("检查窗口长度")
    n = len(days) - h + 1
    totals, counts = [], [0]*len(days)
    for i in range(n):
        totals.append(sum(days[i:i+h]))
        for j in range(i, i+h):
            counts[j] += 1
    assert sum(counts) == n*h
    ss = sum(c*c for c in counts)
    return totals, sigma*sqrt(h/n), sigma*sqrt(ss)/n

toy, _, se = audit([2,-1,3,0,-2,4,1], 5, 1)
assert toy == [2,4,6] and isclose(se**2, 37/9)
rng = Random(42)
days = (read_days(sys.argv[1]) if len(sys.argv) > 1
        else [round(rng.gauss(1, 10), 8) for _ in range(104)])
_, x, y = audit(days, 1, 10)
assert isclose(x, y)
totals, naive, fixed = audit(days, 5, 10)
assert isclose((fixed/naive)**2, 4.92)
print(len(totals), round(totals[0], 4), round(totals[-1], 4))
m = mean(totals)
for se in [naive, fixed]:
    print([round(v, 2) for v in (m, se, m-1.96*se, m+1.96*se)])
