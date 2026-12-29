"""Python 预热参考。用 python practice/check_basics.py --reference 验算。"""
import numpy as np
import pandas as pd


def lookup(rows):
    found = {}
    for day, asset, ret in rows:
        key = (day, asset)
        if key in found:
            raise ValueError(f"重复记录 {key}")
        found[key] = ret
    return found


def attach(grid, quotes):
    keys = ["day", "asset"]
    for table in (grid, quotes):
        for key in keys:
            values = table[key].astype("string").str.strip()
            if values.isna().any() or values.eq("").any():
                raise ValueError("日号和证券代码都必须给出")
    return grid.merge(quotes, on=keys, how="left", validate="one_to_one", sort=False)


def contribution(weights, returns):
    w = np.asarray(weights, dtype=float)
    r = np.asarray(returns, dtype=float)
    if w.ndim != 1 or w.shape != r.shape or w.size == 0:
        raise ValueError("请给出两个非空且等长的一维向量")
    if not np.isfinite(w).all() or not np.isfinite(r).all():
        raise ValueError("权重或收益缺失、无穷")
    return float(np.dot(w, r))
