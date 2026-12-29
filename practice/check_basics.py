"""公开验收。从仓库或解压根目录运行 python practice/check_basics.py。"""
import argparse
import math

import numpy as np
import pandas as pd

from basics import sample

if not __debug__:
    raise SystemExit("验收需要断言，请取消 -O 或 PYTHONOPTIMIZE 后重试")


def rejects(fn, args, reason):
    try:
        fn(*args)
    except ValueError:
        return
    raise AssertionError(f"{fn.__name__} 应抛 ValueError，漏检了{reason}")


def check_lookup(work):
    rows, _, _ = sample()
    expected = {(0, "B2"): -0.03, (1, "B2"): 0.04, (1, "D4"): -0.02, (2, "D4"): 0.005}
    assert work.lookup([]) == {}, "空列表也要返回字典"
    assert work.lookup(rows) == work.lookup(rows[::-1]) == expected, "检查键是否包含日号和证券"
    rejects(work.lookup, (rows + [rows[0]],), "重复但数值相同的键")
    rejects(work.lookup, (rows + [(1, "D4", 0.5)],), "重复且数值不同的键")
    print("通过　1　按日号和证券查收益")


def check_attach(work):
    _, grid, quotes = sample()
    expected = grid.assign(ret=[-0.02, 0.04, np.nan, -0.03])
    for q in (quotes, quotes.iloc[::-1]):
        got = work.attach(grid.copy(), q.copy())
        assert isinstance(got, pd.DataFrame), "attach 应返回 DataFrame"
        pd.testing.assert_frame_equal(got.reset_index(drop=True), expected, check_dtype=False)
    for i, side in enumerate(["左", "右"]):
        tables = [grid, quotes]
        table = tables[i]
        tables[i] = pd.concat([table, table.iloc[:1]], ignore_index=True)
        rejects(work.attach, tables, side + "表重复键")
        for col in ("day", "asset"):
            tables[i] = table.copy()
            tables[i].loc[0, col] = None
            rejects(work.attach, tables, side + "表空键 " + col)
        for blank in ("", "  "):
            tables[i] = table.copy()
            tables[i].loc[0, "asset"] = blank
            rejects(work.attach, tables, side + "表空白证券代码")
    print("通过　2　左表行序、缺报价、重复键和空键")


def check_contribution(work):
    for w, r in [([-0.50, 0.75], [-0.02, 0.04]), ([0.25, 0.25, -0.5], [0.08, -0.02, 0.1])]:
        expected = math.fsum(a*b for a, b in zip(w, r))
        for weights, returns in [(w, r), (np.array(w[::-1]), np.array(r[::-1]))]:
            got = work.contribution(weights, returns)
            assert np.isscalar(got) and math.isclose(got, expected, abs_tol=1e-12), "检查点积和空头符号"
    for w, r in [([], []), ([1, 2], [1]), ([[1]], [[1]]), ([1], [[1]]),
                 ([1], [np.nan]), ([np.inf], [1]), ([1], [-np.inf])]:
        rejects(work.contribution, (w, r), f"无效输入 {w} 和 {r}")
    print("通过　3　点积、共同换序、长度、维数和非有限值")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference", action="store_true", help="检查参考包中的实现")
    parser.add_argument("--task", choices=["1", "2", "3"], help="只运行一题，默认依次运行")
    args = parser.parse_args()
    if args.reference:
        try:
            from answers import basics as work
        except ImportError:
            parser.error("请在含 practice/answers/basics.py 的参考包中运行 --reference")
    else:
        import basics as work
    for n, test in enumerate([check_lookup, check_attach, check_contribution], 1):
        if args.task is None or args.task == str(n):
            try:
                test(work)
            except NotImplementedError as err:
                raise SystemExit(f"待实现 · practice/basics.py · {err}") from None
