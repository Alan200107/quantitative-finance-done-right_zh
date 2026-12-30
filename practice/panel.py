"""第 2 章 → 项目 A。先预测，再填三个函数。直接运行此文件只看原始输入。

依赖 numpy、pandas。从仓库或解压根目录运行 python practice/check_panel.py。
小样本是教学模拟，B2、D4 复用项目 A 的代号，价格和日期另造以便手算。
"""
import numpy as np
import pandas as pd


def sample():
    """返回乱序的决策网格、行情、财报。交易日由网格给定，时间统一用 UTC。"""
    dates = pd.to_datetime([
        "2025-04-18", "2025-04-21", "2025-04-22", "2025-04-23",
        "2025-04-24", "2025-04-25", "2025-04-28", "2025-04-29",
        "2025-04-30", "2025-05-02", "2025-05-05", "2025-05-06",
    ], utc=True)
    grid = pd.MultiIndex.from_product(
        [range(len(dates)), ["B2", "D4"]], names=["day", "asset"]
    ).to_frame(index=False)
    grid["cutoff"] = dates[grid["day"]] + pd.Timedelta(hours=16)

    # 行情列名同项目 A 的 market.csv。缺报价时整行缺失。
    prices = {
        "B2": ([99, 100, 101, 102, 103, 104, 105, 108, 109, 110, 111, 112],
               [100, 101, 103, 105, 110, 111, 112, 121, 124, 127, 130, 145]),
        "D4": ([None, 50, 51, None, 53, 54, 55, 56, 57, 58, 59, 60],
               [None, 50, 51, None, 55, 56, 58, 60, 62, 63, 66, 69]),
    }
    rows = []
    for asset, (opens, closes) in prices.items():
        for day, (op, cl) in enumerate(zip(opens, closes)):
            if op is not None:
                late = asset == "B2" and day == 4
                rows.append((day, asset, op, cl, day + int(late)))
    bars = pd.DataFrame(rows, columns=["day", "asset", "open", "close", "close_available_day"])

    # 单季、单指标、全量快照。B2 有一版先入库、后解除发布限制。
    reports = pd.DataFrame([
        ("B2", "04-18 15:48", "04-18 16:00", 7),
        ("B2", "04-22 15:50", "04-23 16:00", 9),
        ("B2", "04-30 16:01", "04-30 15:59", 13),
        ("D4", "04-21 15:56", "04-21 15:58", 70),
        ("D4", "04-25 10:01", "04-25 10:08", 90),
    ], columns=["asset", "released", "received", "value"])
    for col in ["released", "received"]:
        reports[col] = pd.to_datetime("2025-" + reports[col], utc=True)
    return tuple(df.sample(frac=1, random_state=41).reset_index(drop=True)
                 for df in (grid, bars, reports))


def asof_reports(grid, reports):
    """用 merge_asof 返回 day, asset, known_at, value，保留全部决策键。

    先丢弃 released 或 received 缺失的快照，known_at 取两者中较晚者。
    只取同股严格早于 cutoff 的最后一版。
    每只股票按可用时间依次修订，无并列。无版本则时间、数值均缺失。
    """
    raise NotImplementedError("先实现 asof_reports，检查同刻和先入库的两种边界")


def version_events(reports):
    """选做。单季单指标，只留下各股最高可见版本发生变化的原始行。

    另有整数 version 列。同一可用时刻只留最高版本。结合已写好的
    asof_reports 验收，运行 python practice/check_panel.py --versions。
    """
    if reports[["asset", "version", "value"]].isna().any().any():
        raise ValueError("证券、版本或快照值缺失")
    if reports.duplicated(["asset", "version"]).any():
        raise ValueError("每股版本号必须唯一")
    valid = reports.dropna(subset=["released", "received"])
    # 先算可用时间。如何排序后用分组 cummax 识别真正的升级？
    raise NotImplementedError("选做 · 实现 version_events，不能让迟到旧版覆盖新版")


def features(grid, bars, lookback=3):
    """用分组 shift 和 rolling 返回 day, asset, mom, prior3, y5, ready_day。

    grid 给出每股连续交易日的完整键，只用 day 和 asset。拒绝重复键（ValueError）。
    mom 是 lookback 个区间的收盘涨幅，prior3 是此前三个交易日的收盘均价。
    每个所需收盘价都必须在决策日或之前可用，缺任何必需值就留空。
    y5 只按 t+1 和 t+6 的开盘价算简单收益，ready_day 为标签揭晓日。
    任一开盘价缺失则两列均空。不删行、不填价格、不提前舍入。
    """
    raise NotImplementedError("实现 features，先补齐键，再按股票和交易日顺序移动")


def assert_isolation(before, after, asset, first_day, field):
    """比较两表的同名数值列。表含 day、asset，行序可不同。

    键集须相同且无重复。仅指定股票从 first_day 起允许变，且至少变一处。
    比较用 np.isclose，rtol=atol=1e-10，同位置缺失视作相等。
    满足则正常返回，任一违规均抛 AssertionError。
    """
    raise NotImplementedError("实现 assert_isolation，并故意使一次测试失败")


if __name__ == "__main__":
    grid, bars, reports = sample()
    print(grid.sort_values(["day", "asset"]).to_string(index=False))
    print(bars.sort_values(["asset", "day"]).to_string(index=False))
    print(reports.sort_values(["asset", "released"]).to_string(index=False))
