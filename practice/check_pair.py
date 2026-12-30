"""先验三期短表，再用 --ledger results_A/ledger.csv 验 A01 留出期。"""
import argparse
from itertools import accumulate
from math import isclose
from operator import mul
from statistics import mean

from pair import interval, read_ledger


def compare(label, got, expected):
    if len(got) != len(expected):
        raise AssertionError(f"{label} 数量不符，得到 {len(got)}，预期 {len(expected)}")
    for i, (a, b) in enumerate(zip(got, expected), 1):
        if not isclose(a, b, rel_tol=1e-9, abs_tol=1e-8):
            raise AssertionError(f"{label} 第 {i} 项核对失败，得到 {a}，预期 {b}")


def short_test(work):
    def row(rule, start, net, turnover, initial, end):
        return dict(split="test", rule=rule, entry=start, exit=start+5, net_bp=net,
                    turnover=turnover, initial_nav=initial, end_nav=end)

    rows = [row("sector", 6, -1000, 2, 100, 90), row("global", 6, 500, 2, 100, 105),
            row("sector", 11, 2000, 0.5, 90, 108), row("global", 11, -2000, 1, 105, 84),
            row("sector", 16, -500, 2, 108, 102.6), row("global", 16, 0, 3, 84, 84)]
    mixed = [dict(rows[0], split="dev", turnover=99)] + [rows[i] for i in (5, 2, 1, 4, 3, 0)]
    expected = [(6, 11, -1000, -1500), (11, 16, 2000, 4000), (16, 21, -500, -500)]
    if work.pair(mixed) != expected or work.pair(rows) != expected:
        raise AssertionError("核对日期、差值方向和 split，打乱行序不应改变配对")
    for label, bad in [
        ("空表", []), ("重复", rows + rows[:1]), ("单侧缺失", rows[1:]),
        ("两侧同时断档", rows[:2] + rows[4:]),
        ("持有期错误", rows[:4] + [dict(r, exit=22) for r in rows[4:]]),
        ("未知规则", rows + [dict(rows[0], rule="other")]),
    ]:
        try:
            work.pair(bad)
        except ValueError:
            continue
        raise AssertionError(f"{label} 应抛 ValueError")
    print("通过 · 日期配对、行序、开发期隔离、六个坏输入")
    compare("行业内风险", work.risk(mixed, "sector"), (1.5, 0.10))
    compare("全市场风险", work.risk(mixed, "global"), (2, 0.20))
    for end in (84.99, 85, 85.01):
        sample = [row("sector", 6, (end-100)*100, 2, 100, end)]
        _, loss = work.risk(sample, "sector")
        if (loss > 0.15) != (end < 85):
            raise AssertionError(f"100 跌到 {end}，检查 15% 回撤上限和浮点舍入")
    print("通过 · 两套换手与回撤，含首期亏损")


def check_ledger(work, path):
    rows = read_ledger(path)
    paired = work.pair(rows)
    dates = [(t, t+5) for t in range(321, 636, 5)]
    if [tuple(r[:2]) for r in paired] != dates:
        raise AssertionError("A01 应有 63 组留出期，首组 321 到 326，末组 631 到 636")
    # 按完整日历逐期重建收益，用毛收益和成本核对净值，再从净值独立还原两列差。
    net = {}
    for rule in ("sector", "global"):
        run = [r for r in rows if r["split"] == "test" and r["rule"] == rule]
        run.sort(key=lambda r: r["entry"])
        if [(r["entry"], r["exit"]) for r in run] != dates:
            raise AssertionError(f"{rule} 持有期异常")
        # A01 每段从 100 万开始，没有外部出入金。逐期收益比无法发现本金跳变。
        compare(rule + " 期初净值衔接", [r["initial_nav"] for r in run],
                [1_000_000] + [r["end_nav"] for r in run[:-1]])
        net[rule] = [(r["end_nav"]/r["initial_nav"] - 1)*1e4 for r in run]
        compare(rule + " 净收益", [r["net_bp"] for r in run], net[rule])
        compare(rule + " 费用", net[rule],
                [r["gross_bp"] - r["trading_bp"] - r["borrow_bp"] for r in run])
        # 费率与滑点合计 1.5 bp。用逐期净收益连乘，枚举所有在前的高点。
        compare(rule + " 逐期换手", [r["turnover"] for r in run],
                [r["trading_bp"]/1.5 for r in run])
        turnover = mean(r["trading_bp"] for r in run) / 1.5
        nav = list(accumulate((1+r["net_bp"]/1e4 for r in run), mul, initial=1.0))
        worst = max(1-nav[j]/nav[i] for j in range(len(nav)) for i in range(j+1))
        compare(rule + " 风险", work.risk(rows, rule), (turnover, worst))
        print(f"{rule} 平均换手 {turnover:.3f}，期末最大回撤 {worst:.2%}")
    for index, label in ((2, "行业内减现金"), (3, "行业内减全市场")):
        values = [r[index] for r in paired]
        expected = [a if index == 2 else a-b for a, b in zip(net["sector"], net["global"])]
        compare(label, values, expected)
        lo, hi = interval(values)
        print(f"{label} · 63 期均值 {mean(values):+.2f} bp，近似 95% 区间 [{lo:+.2f}, {hi:+.2f}]")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference", action="store_true")
    parser.add_argument("--ledger", help="A01 完整账本路径")
    args = parser.parse_args()
    if args.reference:
        try:
            from answers import pair as work
        except ImportError:
            parser.error("空白包不含答案，请在含 practice/answers/pair.py 的参考包中核验")
    else:
        import pair as work
    try:
        short_test(work)
        if args.ledger:
            check_ledger(work, args.ledger)
    except NotImplementedError as exc:
        raise SystemExit(f"待实现 · {exc}（编辑 practice/pair.py 后重试）") from None
