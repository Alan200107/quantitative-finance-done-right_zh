"""练习二。写下预判后补全三处，运行 python practice/check_monitor.py。"""
import numpy as np
import pandas as pd

from cases import BATCH, COST, GAP


def calibration(book, asof, chosen):
    """截至 asof，纸面 chosen 组的 (n, 平均预报, 命中率, Brier)。空组返回 None。"""
    raise NotImplementedError("先筛到期标签，包括停机后纸面机会")


def replay(book):
    """只根据当日已知信息，返回首个停机决策日（整数）。无则返回 None。"""
    # 信号日升序。每日已有两个 chosen。只在本账本出现的信号日决策。
    raise NotImplementedError("整批到齐，才可读取该批 win")


def impact(book, stop):
    """全期标签到齐后，返回 (执行覆盖率, 不停机净 bp, 停机净 bp)。"""
    # 两项损益都按全部机会平均，stop 日开始暂停，不追溯，不重启。
    raise NotImplementedError("stop 可能为 None")
