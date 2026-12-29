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
    print("通过　严格时间、入库延迟、提前入库与同股版本")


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
    parser.add_argument("--market", type=Path, help="可选，项目 A 的开发期 market.csv")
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
        check_reports(work)
        check_features(work)
        check_isolation(work)
        if args.market:
            check_market(work, args.market)
    except (NotImplementedError, AssertionError) as exc:
        raise SystemExit(f"未通过　{exc}") from None


if __name__ == "__main__":
    main()
