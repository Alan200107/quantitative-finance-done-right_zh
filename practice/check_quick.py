"""从仓库或解压根目录运行 python practice/check_quick.py。只需标准库。"""
import argparse
from math import isclose

import quick


def require(ok, message):
    if not ok:
        raise AssertionError(message)


def check_visible(work):
    rows = quick.ROWS
    first = work.visible(rows.copy(), 5)
    require(isinstance(first, dict), "visible 应返回字典")
    require(set(first) == {"B2", "C1", "D4"}, "截止 5，检查同刻收到和暂时缺信号的证券")
    require(first["B2"] == (1, 70), "B2 的新版此时已公开，系统收到了吗？")
    require(first["D4"] == (1, 60), "D4 的公开时刻恰好等于截止")
    require(first["C1"] == (2, 55), "C1 的旧版晚到，检查版本号")
    require(first == work.visible(rows[::-1], 5), "倒序读入不应影响快照")
    require(work.visible(rows.copy(), 1) == {}, "没有可见信号时应返回空字典")
    at6 = {"C1": (2, 55), "B2": (1, 70), "D4": (2, 75), "A0": (1, 90)}
    for t, expected in [(6, at6), (7, {**at6, "B2": (2, 45)})]:
        for order in (rows.copy(), rows[::-1]):
            require(work.visible(order, t) == expected,
                    f"截止 {t}，核对全部版本。D4 两版都能成交，名单相同不代表版本正确")
    require(work.visible([("X", 3, 4, 2, 70)], 4) == {}, "提前收到也须等公开")
    print("通过　两条时间边界、迟到旧版与乱序")


def verify(result, assets, mean, case):
    require(isinstance(result, tuple) and len(result) == 2, "evaluate 应返回二元组")
    trades, net = result
    require(trades == assets, f"{case} 的成交名单或顺序有误，检查门槛和决策依据")
    require(isclose(net, mean, rel_tol=1e-10, abs_tol=1e-10),
            f"{case} 的平均净收益有误，检查分母和每笔成交的两边费用")


def check_accounting(work):
    # 另给一张手算小表，隔离时间选择和记账错误。
    snapshot = {"X": (1, 60), "Y": (3, 59), "Z": (2, 81)}
    offers = [("Z", -3), ("W", 50), ("X", 8), ("Y", 40)]
    verify(work.evaluate(offers, snapshot), ["Z", "X"], 0.25, "单边 1 bp")
    verify(work.evaluate(offers, snapshot, fee_bp=0.25), ["Z", "X"], 1.0, "单边 0.25 bp")
    verify(work.evaluate(offers, {}), [], 0.0, "没有信号")
    # 改变事后收益符号，只应改变账本。
    changed = [("Z", 3), ("W", -50), ("X", -8), ("Y", -40)]
    verify(work.evaluate(changed, snapshot), ["Z", "X"], -2.25, "毛收益反向")
    verify(work.evaluate([("X", 4), ("Y", 10)], snapshot), ["X"], 1.0, "仅两个机会")
    print("通过　60% 边界、未成交、双边费用、全部机会分母与事后收益隔离")


def check_future(work):
    def replay(rows, cutoff):
        snapshot = work.visible(rows.copy(), cutoff)
        return snapshot, work.evaluate(quick.OPPORTUNITIES.copy(), snapshot)

    # 仅修改晚到版的预测，任何已发生的决策都不应受它影响。
    revised = [("B2", 2, 4, 6, 95) if row[:2] == ("B2", 2) else row for row in quick.ROWS]
    original = replay(quick.ROWS, 5)
    verify(original[1], ["B2", "D4"], 0.5, "截止 5")
    require(replay(revised, 5) == original, "改动未来的 B2 版本改变了历史快照或账本")
    middle = replay(quick.ROWS, 6)
    verify(middle[1], ["B2", "D4", "A0"], -1.5, "截止 6")
    require(replay(revised, 6) == middle, "同刻收到的 B2 修订不能改变截止 6 的结果")
    # 正对照。等到这版可见后，改动必须真正改变决策。
    old, new = replay(quick.ROWS, 7), replay(revised, 7)
    require(old[0].get("B2") == (2, 45) and new[0].get("B2") == (2, 95),
            "截止 7 未读到 B2 的实际修订值")
    verify(old[1], ["D4", "A0"], -3.5, "截止 7 原表")
    verify(new[1], ["B2", "D4", "A0"], -1.5, "截止 7 改动后")
    for t, (snap, result), net in [(6, middle, -.375), (7, old, -2.75)]:
        verify(work.evaluate(quick.OPPORTUNITIES.copy(), snap, .25), result[0], net, f"截止 {t} 降费")
    print("通过　修改未来版本，历史不变，新版可见后成交和净额确实变化")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference", action="store_true", help="仅在参考包中检查参考实现")
    args = parser.parse_args()
    work = quick
    if args.reference:
        try:
            from answers import quick as work
        except ImportError:
            parser.error("空白包不含答案，请在含 practice/answers/quick.py 的参考包中核验")
    try:
        check_visible(work)
        check_accounting(work)
        check_future(work)
    except NotImplementedError as err:
        raise SystemExit(f"待实现 · practice/quick.py · {err}") from None
    except AssertionError as err:
        raise SystemExit(f"未通过 · {err}") from None


if __name__ == "__main__":
    main()
