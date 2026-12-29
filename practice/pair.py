"""A01 核账。只填 pair 和 risk，运行 python practice/check_pair.py。"""
import csv
from math import isfinite
from random import Random
from statistics import mean


def pair(rows):
    """返回按日期升序的 [(entry, exit, 行业内减现金bp, 行业内减全市场bp), ...]。"""
    # 只看 split=test。日期和数值已读成 int 和 float。
    # 建两本以 (entry, exit) 为键的字典，写入前查重复。
    # 空表、未知规则、单侧缺期、非五日或两期不相接时抛 ValueError。
    raise NotImplementedError("1. 按持有期配对")


def risk(rows, rule):
    """配对通过后调用。返回该规则的 (平均换手, 最大回撤)，回撤用正小数。"""
    # 选 test 及指定 rule，按 entry 升序。初始高点是首期 initial_nav。
    # turnover 已含末期清仓，end_nav 是期末净值。
    raise NotImplementedError("2. 复算换手和回撤")


def read_ledger(path):
    with open(path, encoding="utf-8-sig", newline="") as file:
        rows = list(csv.DictReader(file))
    for row in rows:
        for key in ("entry", "exit"):
            row[key] = int(row[key])
        for key in ("initial_nav", "end_nav", "turnover", "net_bp",
                    "gross_bp", "trading_bp", "borrow_bp"):
            row[key] = float(row[key])
            if not isfinite(row[key]):
                raise ValueError(f"{key} 应为有限数")
        if min(row["initial_nav"], row["end_nav"]) <= 0:
            raise ValueError("净值必须为正")
    return rows


def interval(values):
    """同 A01 的 interval。传入时间有序的逐期净差，返回近似 95% 区间。"""
    n = len(values)
    if not n:
        raise ValueError("净差不能为空")
    rng = Random(2028)
    means = []
    for _ in range(1000):
        sample = []
        for _ in range(0, n, 4):
            start = rng.randrange(n)
            sample.extend(values[(start+i) % n] for i in range(4))
        means.append(sum(sample[:n]) / n)
    means.sort()
    return means[24], means[974]
