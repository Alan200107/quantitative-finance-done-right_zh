"""练习 C 的共用教学数据与接口。交易日和随机数流与原项目 C 一致。"""
from itertools import product
import random

import pandas as pd


STATES = list(product((-1, 1), repeat=2))
TRAIN = list(range(1, 597, 5))
VALID = list(range(606, 802, 5))
TEST = list(range(811, 1107, 5))
FOLDS = [VALID[i:i+10] for i in range(0, len(VALID), 10)]
MODELS = ("linear", "cross", "tree")
COST = 1.0
BATCH = 10
GAP = 0.25


def panel(seed=2027, *, holdout=False, drift=True):
    """默认只生成开发集。留出集复用同一随机数流，稳定与突变场景逐笔配对。"""
    rng = random.Random(seed)
    rows = []
    for t in TRAIN + VALID + (TEST if holdout else []):
        states = STATES.copy()
        rng.shuffle(states)
        for asset, (x, z) in zip("ABCD", states):
            p = 0.80 if x == z else 0.40
            if drift and t >= TEST[len(TEST)//2]:
                p = 0.43 if x == z else 0.37
            win = int(rng.random() < p)
            if not holdout or t >= TEST[0]:
                rows.append((t, asset, x, z, t+1, t+6, win))
    cols = ["day", "asset", "x1", "x2", "entry", "maturity", "win"]
    return pd.DataFrame(rows, columns=cols)


def validate_scores(rows, name):
    """本练习每日 A–D 各一笔。评分前拦住重复机会和缺失值。"""
    if (rows.empty or rows.day.isna().any() or not rows.asset.isin(list("ABCD")).all()
            or rows.duplicated(["day", "asset"]).any() or not rows.groupby("day").size().eq(4).all()):
        raise ValueError("每个信号日必须有 A、B、C、D 各一笔")
    if not rows.win.isin([0, 1]).all():
        raise ValueError("每笔机会都需要成熟的 0/1 标签")
    if rows[name].isna().any() or not rows[name].between(0, 1).all():
        raise ValueError("每笔机会都需要 0 到 1 之间的概率")


def score(history, block, fit_predict):
    """每个候选单独拟合。传给预测器的待评分行只含两个特征。"""
    out = block.copy()
    for name in MODELS:
        out[name] = fit_predict(history, block[["x1", "x2"]], name)
    return out


# 练习二独立使用的冻结快照。先在开发集选型，最后用 check_train.py --test 核对。
FROZEN = {(-1, -1): .81875, (-1, 1): .43125, (1, -1): .36250, (1, 1): .85625}


def paper(seed=2027, *, drift=True):
    """返回逐日纸面账本，包括跳过的机会。win 在 maturity 之前不可用。"""
    rows = panel(seed, holdout=True, drift=drift)
    rows["p"] = [FROZEN[s] for s in zip(rows.x1, rows.x2)]
    ranked = rows.sort_values(["day", "p", "asset"], ascending=[True, False, True])
    rows["chosen"] = ranked.groupby("day").cumcount() < 2
    return rows[["day", "asset", "maturity", "p", "chosen", "win"]]
