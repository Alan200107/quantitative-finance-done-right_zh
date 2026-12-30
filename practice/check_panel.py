"""公开测试只用原始输入、手算检查点和干预实验，不调用另一份实现生成期望值。"""
import argparse
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

import numpy as np
import pandas as pd
import panel as starter


KEY = ["day", "asset"]


def require(ok, message):
    if not ok:
        raise AssertionError(message)


def check_keys(grid, table, fields):
    require(isinstance(table, pd.DataFrame), "返回值必须是 DataFrame")
    require(set(KEY + fields) <= set(table), f"缺输出列，应包含 {KEY + fields}")
    keys = grid.set_index(KEY).sort_index().index
    index = table.set_index(KEY).sort_index().index
    require(keys.equals(index), "输出必须恰好保留所有决策键，包括缺报价或无财报的行")
    return table.set_index(KEY).sort_index()


def probe(table, day, asset, **expected):
    for col, value in expected.items():
        got = table.at[(day, asset), col]
        if value is None:
            ok = pd.isna(got)
        elif isinstance(value, pd.Timestamp):
            ok = pd.notna(got) and got == value
        else:
            ok = pd.notna(got) and np.isclose(got, value, rtol=1e-10, atol=1e-10)
        require(ok, f"请手查 {asset} 第 {day} 日 {col}，你的结果为 {got}")


def check_reports(work):
    grid, _, reports = starter.sample()
    out = work.asof_reports(grid, reports)
    v = check_keys(grid, out, ["known_at", "value"])
    probe(v, 0, "B2", value=None, known_at=None)
    probe(v, 1, "D4", value=70)
    probe(v, 2, "B2", value=7)
    probe(v, 3, "B2", value=7, known_at=pd.Timestamp("2025-04-18 16:00Z"))
    probe(v, 4, "B2", value=9, known_at=pd.Timestamp("2025-04-23 16:00Z"))
    probe(v, 8, "B2", value=9)
    probe(v, 9, "B2", value=13, known_at=pd.Timestamp("2025-04-30 16:01Z"))
    probe(v, 11, "D4", value=90)
    for col in ("released", "received"):
        missing = reports.copy()
        missing.loc[missing.value == 9, col] = pd.NaT
        prior = check_keys(grid, work.asof_reports(grid.copy(), missing), ["known_at", "value"])
        probe(prior, 4, "B2", value=7, known_at=pd.Timestamp("2025-04-18 16:00Z"))
        probe(prior, 9, "B2", value=13)
    print("通过　严格时间、入库延迟、提前入库与同股版本")


def check_versions(work):
    """把 quick 的整数时刻映射为 UTC 时间。对照逐点枚举，完全独立于两种连接。"""
    from quick import ROWS, OPPORTUNITIES

    def clock(t):
        return pd.Timestamp("2025-04-01 16:00Z") + pd.Timedelta(days=t)

    grid = pd.DataFrame([(t, asset, clock(t)) for t in range(3, 8)
                         for asset, _ in OPPORTUNITIES], columns=KEY + ["cutoff"])
    reports = pd.DataFrame(ROWS, columns=["asset", "version", "released", "received", "value"])
    for col in ("released", "received"):
        reports[col] = reports[col].map(clock)

    fields = ['known_at', 'value']

    def query(table):
        events = work.version_events(table.copy())
        require(not events.duplicated(["asset", "version"]).any(), "升级事件不能重复")
        times = events[["released", "received"]].max(axis=1)
        require(not events.assign(t=times).duplicated(["asset", "t"]).any(), "同股同刻只留最高版本")
        return check_keys(grid, work.asof_reports(grid.copy(), events), fields)[fields]

    plain = check_keys(grid, work.asof_reports(grid.copy(), reports.drop(columns="version")),
                       fields)[fields]
    revised = query(reports)
    for t, asset, _ in grid.itertuples(index=False, name=None):
        candidates = [(v, max(r, s), x) for a, v, r, s, x in ROWS if a == asset and r < t and s < t]
        if candidates:
            _, time, value = max(candidates)
            probe(revised, t, asset, known_at=clock(time), value=value)
        else:
            probe(revised, t, asset, known_at=None, value=None)
    probe(plain, 5, "C1", value=90, known_at=clock(4))
    for asset in ["B2", "D4", "A0"]:
        pd.testing.assert_frame_equal(plain.xs(asset, level="asset"), revised.xs(asset, level="asset"))
    print("截止 5 · C1 最近到达 90（时刻 4），最高可见版本 55（时刻 3）")

    late = reports.copy()
    late.loc[(late.asset == "C1") & (late.version == 1), "value"] = 999
    pd.testing.assert_frame_equal(query(late.iloc[::-1]), revised)
    # 同刻两个新版，另有两个更高的版本各缺一个时间。其他股票逐格不变。
    extra = pd.DataFrame([("C1", 3, clock(4), clock(5), 35), ("C1", 4, clock(5), clock(3), 25),
                          ("C1", 5, pd.NaT, clock(4), 95), ("C1", 6, clock(3), pd.NaT, 96)],
                         columns=reports.columns)
    changed = pd.concat([reports, extra], ignore_index=True)
    expected = revised.copy()
    for t in [6, 7]:
        expected.at[(t, "C1"), "value"] = 25
        expected.at[(t, "C1"), "known_at"] = clock(5)
    for table in (changed, changed.iloc[::-1]):
        pd.testing.assert_frame_equal(query(table), expected)
    for bad in (pd.concat([reports, reports.iloc[:1]]), reports.assign(version=np.nan),
                reports.assign(asset=None), reports.assign(value=np.nan)):
        try:
            work.version_events(bad)
        except ValueError:
            continue
        raise AssertionError("重复版本或缺少证券、版本、数值应报错")
    print("通过　20 个决策键、严格双截止、迟到旧版、同刻并列、缺失与跨股隔离")


def check_features(work):
    grid, bars, _ = starter.sample()
    cols = ["mom", "prior3", "y5", "ready_day"]
    out = work.features(grid, bars)
    p = check_keys(grid, out, cols)
    probe(p, 0, "B2", mom=None, prior3=None, y5=0.05, ready_day=6)
    probe(p, 2, "D4", y5=None, ready_day=None)
    probe(p, 3, "B2", mom=0.05, prior3=304/3)
    probe(p, 4, "B2", mom=None, prior3=103, y5=7/104, ready_day=10)
    probe(p, 4, "D4", mom=0.1, prior3=None)
    probe(p, 5, "B2", prior3=106)
    probe(p, 5, "D4", y5=5/55, ready_day=11)
    probe(p, 6, "D4", mom=None, prior3=None, y5=None, ready_day=None)
    probe(p, 7, "B2", mom=0.1, prior3=111)
    probe(p, 7, "D4", mom=5/55, prior3=169/3)
    require(p.notna().sum()[cols].tolist() == [15, 14, 11, 11], "逐列检查有效行数，留意股票边界")

    delayed = bars.copy()
    delayed.loc[(delayed.asset == "B2") & (delayed.day == 4), "close_available_day"] = 8
    q = check_keys(grid, work.features(grid, delayed, lookback=2), cols)
    probe(q, 5, "B2", mom=6/105, prior3=None)
    probe(q, 6, "B2", mom=None, prior3=None)
    probe(q, 7, "B2", mom=10/111, prior3=None)
    probe(q, 8, "B2", prior3=344/3)
    for a, b in [(pd.concat([grid, grid.iloc[:1]]), bars), (grid, pd.concat([bars, bars.iloc[:1]]))]:
        try:
            work.features(a, b)
        except ValueError:
            continue
        raise AssertionError("重复 (day, asset) 时应抛 ValueError")
    print("通过　交易日缺口、端点、严格三日窗、迟到数据、成熟日与重复键")


def check_isolation(work):
    grid, bars, reports = starter.sample()
    before = work.features(grid, bars)
    changed = bars.copy()
    changed.loc[(changed.asset == "B2") & (changed.day == 7), "close"] *= 2
    after = work.features(grid, changed).iloc[::-1]
    # 独立检查一次，再验证学生写的断言确实能抓住坏实现。
    p = check_keys(grid, after, ["mom", "prior3"])
    probe(p, 7, "B2", mom=1.2, prior3=111)
    probe(p, 8, "B2", prior3=155)
    probe(p, 7, "D4", mom=5/55)
    work.assert_isolation(before, after, "B2", 7, "mom")
    work.assert_isolation(before, after, "B2", 8, "prior3")

    old = work.asof_reports(grid, reports)
    revised = reports.copy()
    revised.loc[revised["value"] == 9, "value"] = 900
    new = work.asof_reports(grid, revised)
    probe(check_keys(grid, new, ["value"]), 4, "B2", value=900)
    work.assert_isolation(old, new, "B2", 4, "value")

    def reject(bad, reason):
        try:
            work.assert_isolation(before, bad, "B2", 7, "mom")
        except AssertionError:
            return
        raise AssertionError("断言漏检了" + reason)

    reject(before.copy(), "输入变化却没有任何响应")
    reject(after.iloc[1:], "输出丢行")
    reject(pd.concat([after, after.iloc[:1]]), "输出重复")
    for asset, day, why in [("B2", 3, "未来影响过去"), ("D4", 8, "跨股票污染"),
                            ("D4", 6, "缺口被回填")]:
        bad = after.copy()
        bad.loc[(bad.asset == asset) & (bad.day == day), "mom"] = -0.99
        reject(bad, why)
    print("通过　未来扰动、正对照、股票隔离与故意破坏的输出")


def check_market(work, path):
    bars = pd.read_csv(path)
    require(bars.day.min() == 0 and bars.day.max() == 319 and len(bars) == 6355,
            "--market 需要 A01 开发期原始 market.csv，请用 --dev 生成")
    grid = pd.MultiIndex.from_product([range(320), bars.asset.unique()], names=KEY).to_frame(index=False)
    p = check_keys(grid, work.features(grid, bars, lookback=20), ["mom", "y5", "ready_day"])
    probe(p, 64, "D4", mom=None)
    probe(p, 65, "D4", mom=0.08140917014894, y5=0.01298766277696, ready_day=71)
    require(p.mom.count() == 5955, "请逐日核对可打分行数")
    print(f"通过　A01 开发期 {len(p)} 个键，{p.mom.count()} 个有效得分，D4 第 65 日 {p.at[(65, 'D4'), 'mom']:.6%}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference", action="store_true", help="单独运行参考实现，默认只检查学生文件")
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--versions", action="store_true", help="只验收 quick 与面板的乱序版本变式")
    modes.add_argument("--market", type=Path, help="可选，项目 A 的开发期 market.csv")
    args = parser.parse_args()
    work = starter
    if args.reference:
        path = Path(__file__).resolve().parent / "answers" / "panel.py"
        if not path.is_file():
            parser.error("空白包不含参考实现，请在参考包根目录运行 --reference")
        spec = spec_from_file_location("panel_reference", path)
        work = module_from_spec(spec)
        spec.loader.exec_module(work)
    try:
        if args.versions:
            check_versions(work)
            return
        check_reports(work)
        check_features(work)
        check_isolation(work)
        if args.market:
            check_market(work, args.market)
    except NotImplementedError as exc:
        raise SystemExit(f"待实现 · practice/panel.py · {exc}") from None
    except AssertionError as exc:
        raise SystemExit(f"未通过　{exc}") from None


if __name__ == "__main__":
    main()
