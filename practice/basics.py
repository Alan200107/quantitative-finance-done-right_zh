"""Python 预热。运行本文件看输入，分题验收用 python practice/check_basics.py --task 1，题号可换 2、3。"""
import numpy as np
import pandas as pd


def sample():
    """教学模拟。权重在期初确定，ret 为随后一期的简单收益率，用小数。"""
    rows = [(1, "B2", 0.04), (0, "B2", -0.03), (1, "D4", -0.02), (2, "D4", 0.005)]
    grid = pd.DataFrame([
        (1, "D4", -0.50), (1, "B2", 0.75), (0, "D4", 0.50), (0, "B2", 0.50),
    ], columns=["day", "asset", "weight"])
    quotes = pd.DataFrame(rows, columns=["day", "asset", "ret"])
    return rows, grid, quotes


def lookup(rows):
    """输入 (day, asset, ret) 三元组列表。返回 {(day, asset): ret}。

    day 和 asset 均已给出。键重复时，即便收益相同也抛 ValueError。
    """
    raise NotImplementedError("第 1 题　补 lookup")


def attach(grid, quotes):
    """按 day、asset 做 pandas 左连接，保留 grid 所有列及行序，再加 ret。

    左右任一张表的键重复或键中有空值时抛 ValueError。
    配不到收益的行保留，ret 留空。索引不限。
    """
    raise NotImplementedError("第 2 题　补 attach")


def contribution(weights, returns):
    """两个按同一股票顺序排列的列表或数组。用 NumPy 点积返回组合毛收益标量。

    要求两者一维、等长、非空且所有数有限，否则抛 ValueError。
    """
    raise NotImplementedError("第 3 题　补 contribution")


if __name__ == "__main__":
    rows, grid, quotes = sample()
    print(rows)
    print(grid)
    print(quotes)
