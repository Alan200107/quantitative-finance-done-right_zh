"""面板参考实现。样本与命令入口保留在上一层的 panel.py 和 check_panel.py。"""
import numpy as np
import pandas as pd


KEY = ["day", "asset"]


def asof_reports(grid, reports):
    reports = reports.dropna(subset=["released", "received"])
    available = reports[["released", "received"]].max(axis=1)
    versions = reports.assign(known_at=available)
    # 时间键须全表递增。by 隔开股票，无须将股票排在时间之前。
    joined = pd.merge_asof(
        grid.sort_values("cutoff"), versions.sort_values("known_at"),
        left_on="cutoff", right_on="known_at", by="asset",
        direction="backward", allow_exact_matches=False,
    )
    return joined[KEY + ["known_at", "value"]]


def version_events(reports):
    """单季单指标。先把乱序快照压成逐次升级的事件，再交给 asof_reports。"""
    if reports[["asset", "version", "value"]].isna().any().any():
        raise ValueError("证券、版本或快照值缺失")
    if reports.duplicated(["asset", "version"]).any():
        raise ValueError("每股版本号必须唯一")
    valid = reports.dropna(subset=["released", "received"])
    known = valid[["released", "received"]].max(axis=1)
    # 同刻把最高版本排在前面，其余同刻记录和迟到旧版都会低于运行最大值。
    events = valid.assign(known_at=known).sort_values(
        ["known_at", "version"], ascending=[True, False])
    high = events.groupby("asset")["version"].cummax()
    return events.loc[events["version"] == high, reports.columns]


def features(grid, bars, lookback=3):
    # 补交易日键，留下空价格。两个输入各自有重复键时立即报错。
    panel = grid[KEY].merge(bars, how="left", on=KEY, validate="one_to_one")
    panel = panel.sort_values(["asset", "day"])
    g = panel.groupby("asset", sort=False)
    day = panel["day"]

    # 晚到的收盘价以后仍能用。判断两个端点在打分时是否可见。
    early = g["close"].shift(lookback)
    visible = (panel["close_available_day"] <= day) & (
        g["close_available_day"].shift(lookback) <= day
    )
    panel["mom"] = (panel["close"] / early - 1).where(visible)

    # transform 保持原索引。shift 和 rolling 都在组内，要求三天完整。
    average = g["close"].transform(lambda s: s.shift(1).rolling(3).mean())
    latest = g["close_available_day"].transform(lambda s: s.shift(1).rolling(3).max())
    panel["prior3"] = average.where(latest <= day)

    # 以下两列只能在训练筛样和事后评估中使用。
    entry, exit_price = g["open"].shift(-1), g["open"].shift(-6)
    panel["y5"] = exit_price / entry - 1
    panel["ready_day"] = (day + 6).where(panel["y5"].notna())
    return panel[KEY + ["mom", "prior3", "y5", "ready_day"]]


def assert_isolation(before, after, asset, first_day, field):
    # 先按标签对齐，再转为按位置比较的数组。
    a = before.set_index(KEY).sort_index()
    b = after.set_index(KEY).sort_index()
    if not a.index.is_unique or not a.index.equals(b.index):
        raise AssertionError("决策键重复或改变")
    allowed = ((a.index.get_level_values("asset") == asset)
               & (a.index.get_level_values("day") >= first_day))
    same = np.isclose(a[field].to_numpy(dtype=float, na_value=np.nan),
                      b[field].to_numpy(dtype=float, na_value=np.nan),
                      rtol=1e-10, atol=1e-10, equal_nan=True)
    if not same[~allowed].all():
        raise AssertionError(f"{field} 越界变化 {a.index[~allowed & ~same].tolist()[:3]}")
    if same[allowed].all():
        raise AssertionError(f"{field} 的正对照没有变化")
