"""第 11 章试做参考。在本目录运行 python3 参考实现.py，或加 --window 1。"""
import argparse
import csv
import math
from pathlib import Path
from statistics import mean


def read_pnl(path):
    """题面约定 day 从 1 连续编号。遇到坏行即退出，不填充或静默排序。"""
    values = []
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        rows = csv.DictReader(stream)
        if rows.fieldnames != ["day", "pnl_bp"]:
            raise ValueError("列名应为 day,pnl_bp")
        for expected, row in enumerate(rows, 1):
            if None in row or row["day"] != str(expected):
                raise ValueError(f"第 {expected} 条记录的日序或列数错误")
            try:
                value = float(row["pnl_bp"])
            except (TypeError, ValueError) as exc:
                raise ValueError(f"第 {expected} 天的损益格式错误") from exc
            if not math.isfinite(value):
                raise ValueError(f"第 {expected} 天的损益必须是有限数值")
            values.append(value)
    if not values:
        raise ValueError("找不到数据行")
    return values


def review(daily, window=5, sigma=10.0):
    """固定本金，日增量独立同方差，sigma 已知。区间另用正态假设。"""
    if not isinstance(window, int) or not 1 <= window <= len(daily):
        raise ValueError("窗口长度必须是 1 至总日数之间的整数")
    if not math.isfinite(sigma) or sigma <= 0:
        raise ValueError("单日标准差应为有限正数")
    if not all(math.isfinite(value) for value in daily):
        raise ValueError("单日损益应为有限数值")
    n = len(daily) - window + 1
    prefix = [0.0]
    for x in daily:
        prefix.append(prefix[-1] + x)
    sums = [prefix[i + window] - prefix[i] for i in range(n)]
    # 第 j 天出现于起点落在 [j-window+1, j] 与 [0, n-1] 交集内的窗口。
    counts = [min(j, n-1) - max(0, j-window+1) + 1 for j in range(len(daily))]
    sum_sq = sum(c*c for c in counts)
    # 独立复核。相距 k 的两条记录只共享 window-k 个日增量。
    pairs = n*window + 2*sum((n-k)*(window-k) for k in range(1, min(n, window)))
    if sum(counts) != n*window or pairs != sum_sq:
        raise ArithmeticError("两种方法的重叠计数不一致")
    naive = sigma * math.sqrt(window/n)
    corrected = sigma * math.sqrt(sum_sq) / n
    return sums, mean(sums), naive, corrected


def checks():
    test = [2, -1, 3, 0, -2, 4, 1]
    windows, avg, _, corrected = review(test, 5, 1)
    assert windows == [2, 4, 6] and avg == 4
    assert math.isclose(corrected**2, 37/9)
    for h in (1, len(test)):
        _, _, before, after = review(test, h)
        assert math.isclose(before, after)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", type=Path, default=Path(__file__).with_name("daily_pnl.csv"))
    parser.add_argument("--window", type=int, default=5, help="连续日数，默认 5")
    args = parser.parse_args()
    checks()
    windows, avg, naive, corrected = review(read_pnl(args.file), args.window)
    print(f"{len(windows)} 个窗口，首尾为 {windows[0]:.4f}、{windows[-1]:.4f} bp，均值 {avg:.4f} bp")
    for name, se in (("假设窗口独立", naive), ("计入窗口重叠", corrected)):
        print(f"{name}   标准误 {se:.4f} bp   95% 区间 [{avg-1.96*se:.4f}, {avg+1.96*se:.4f}] bp")
    print(f"方差比 {(corrected/naive)**2:.4f}，等效独立窗口数 {len(windows)*(naive/corrected)**2:.2f}")


if __name__ == "__main__":
    main()
