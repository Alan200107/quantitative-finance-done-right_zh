import argparse
import csv
from math import isclose, isfinite, sqrt
from random import Random
from statistics import mean

def read_days(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = csv.reader(f, strict=True)
        if next(rows, None) != ["day", "pnl_bp"]:
            raise ValueError("列名应为 day,pnl_bp")
        days = []
        for i, row in enumerate(rows, 1):
            if len(row) != 2 or row[0] != str(i):
                raise ValueError(f"第 {i} 条记录的列数或日期异常")
            value = float(row[1])
            if not isfinite(value):
                raise ValueError(f"第 {i} 天的损益必须是有限数")
            days.append(value)
    if len(days) != 104:
        raise ValueError("应有 104 天的记录")
    return days

def audit(days, h, sigma=10):
    if not isinstance(h, int) or not 1 <= h <= len(days):
        raise ValueError("检查窗口长度")
    if not isfinite(sigma) or sigma <= 0 or not all(map(isfinite, days)):
        raise ValueError("检查标准差和日损益")
    n = len(days) - h + 1
    totals, counts = [], [0]*len(days)
    for i in range(n):
        totals.append(sum(days[i:i+h]))
        for j in range(i, i+h):
            counts[j] += 1
    assert sum(counts) == n*h
    ss = sum(c*c for c in counts)
    # 用起点相距 k 天的窗口对独立复核。
    assert ss == n*h + 2*sum((n-k)*(h-k) for k in range(1, min(n, h)))
    return totals, sigma*sqrt(h/n), sigma*sqrt(ss)/n

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("file", nargs="?", help="可选的周报 CSV 路径")
    parser.add_argument("--window", type=int, default=5)
    args = parser.parse_args()
    rng = Random(42)
    days = (read_days(args.file) if args.file is not None
            else [round(rng.gauss(1, 10), 8) for _ in range(104)])

    toy, _, se = audit([2, -1, 3, 0, -2, 4, 1], 5, 1)
    assert toy == [2, 4, 6] and isclose(se**2, 37/9)
    for h in (1, len(days)):
        _, a, b = audit(days, h)
        assert isclose(a, b)

    totals, naive, fixed = audit(days, args.window)
    m = mean(totals)
    ratio = (fixed/naive)**2
    print(f"{len(totals)} 个窗口，首尾为 {totals[0]:.4f}、{totals[-1]:.4f} bp")
    for label, se in [("假定独立", naive), ("计入重叠", fixed)]:
        print(label, [round(v, 2) for v in (m, se, m-1.96*se, m+1.96*se)])
    print(f"方差比 {ratio:.4f}，等效独立窗口数 {len(totals)/ratio:.2f}")
