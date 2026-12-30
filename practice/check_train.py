"""开发期公开验算。冻结规则后加 --test。参考包可加 --reference。"""
import argparse
from pathlib import Path
from statistics import mean

import numpy as np
import pandas as pd

from cases import FOLDS, FROZEN, MODELS, STATES, TEST, VALID, panel, score, validate_scores

if not __debug__:
    raise SystemExit("验收需要断言，请取消 -O 或 PYTHONOPTIMIZE 后重试")


def check_fit(history, block):
    """直接检验叶频率和惩罚逻辑回归的一阶条件，不用 sklearn 重训一遍。"""
    bins = history.groupby(["x1", "x2"]).win
    n = bins.size().to_numpy()
    wins = bins.sum().to_numpy()
    assert list(bins.size().index) == STATES
    a, b = np.array(STATES).T
    for name in MODELS:
        grouped = block.groupby(["x1", "x2"])[name]
        p = grouped.mean().to_numpy()
        assert np.isfinite(block[name]).all() and max(grouped.std(ddof=0)) < 1e-8, name
        if name == "tree":
            np.testing.assert_allclose(p, wins/n, err_msg="检查树的特征、深度与训练截止日")
            continue
        assert ((0 < p) & (p < 1)).all(), "需要概率，不能返回预测类别"
        cols = [np.ones(4), a, b] + ([a*b] if name == "cross" else [])
        X = np.column_stack(cols)
        logit = np.log(p/(1-p))
        coef = X.T @ logit / 4
        np.testing.assert_allclose(X @ coef, logit, atol=1e-7, err_msg=name+" 特征不符")
        coef[0] = 0  # 截距不惩罚
        np.testing.assert_allclose(X.T @ (n*p - wins) + coef, 0,
                                   atol=1e-5, err_msg=name+" 检查训练窗和正则强度")


def check_metrics(lab, rows):
    """单独用 Python 排名和计数，避开 pandas 索引对齐的共同错误。"""
    result = {}
    for name in MODELS:
        validate_scores(rows, name)
        wins = 0
        for _, day in rows.groupby("day"):
            # 匹配 Series.round(10) 的浮点舍入口径，Python 的内置 round 在中点可能不同。
            bets = sorted(day.to_dict("records"), key=lambda r: (-np.round(r[name], 10), r["asset"]))[:2]
            wins += sum(r["win"] for r in bets)
        loss = mean((p-y)**2 for p, y in zip(rows[name], rows.win))
        net = (3*wins - 6*(len(rows)//2 - wins))/len(rows)
        result[name] = lab.metrics(rows.copy(), name)
        np.testing.assert_allclose(result[name], (loss, 0.5, net), atol=1e-10,
                                   err_msg=name+" 核对全部机会分母、排名时的 Series.round(10) 与同分顺序")
    return result


def report(lab, rows):
    result = check_metrics(lab, rows)
    for name, (loss, coverage, net) in result.items():
        print(f"{name:6}  Brier {loss:.8f}  覆盖 {coverage:.0%}  bp/机会 {net:+.5f}")
    print(f"每日随机选二的期望 {(9*rows.win.mean()-6)/2:+.5f} bp/机会，空仓 0")
    return result


def check_opportunities(lab):
    rows = pd.DataFrame(dict(day=[606]*4, asset=list("ABCD"), win=[1, 0, 0, 0],
                             linear=[.9, .8, .7, .6]))
    np.testing.assert_allclose(lab.metrics(rows.copy(), "linear"), [.375, .5, -.75])
    # 复制 A 挤掉 B 后仍有四行，若不检查就会把亏损写成 +1.5 bp/机会。
    for bad in (rows.iloc[[0, 0, 2, 3]], rows.iloc[:-1], rows.assign(linear=np.nan),
                rows.assign(win=[1, np.nan, 0, 0]), rows.assign(linear=1.01)):
        try:
            lab.metrics(bad.copy(), "linear")
        except ValueError:
            continue
        raise AssertionError("检查 metrics 是否保留了 validate_scores，不能重复计分或跳过缺失行")


def main(lab, test):
    dev = panel()
    history = dev[dev.maturity <= VALID[0]]
    block = dev[dev.day.isin(FOLDS[0])]
    check_fit(history, score(history, block, lab.fit_predict))
    print("首折三种拟合通过")
    check_opportunities(lab)
    tied = block.assign(**{m: 0.5 for m in MODELS}, win=block.asset.isin(["A", "B"]).astype(int))
    check_metrics(lab, tied.sample(frac=1, random_state=1))
    # C 的原始概率略高于 B，经十位舍入同分。按代码选 B，漏掉唯一胜场 C。
    edge = pd.DataFrame(dict(day=[606]*4, asset=list("ABCD"), win=[0, 0, 1, 0]))
    for m in MODELS:
        edge[m] = [.7, .5, .50000000005, .4]
    check_metrics(lab, edge)
    print("同分排序与净额通过")
    out, winner = lab.walk_forward(dev.copy())
    keys = ["day", "asset"]
    out = out.sort_values(keys).reset_index(drop=True)
    pd.testing.assert_frame_equal(out[dev.columns], dev[dev.day.isin(VALID)].reset_index(drop=True))
    for dates in FOLDS:
        history = dev[dev.maturity <= dates[0]]
        check_fit(history, out[out.day.isin(dates)])
        print(f"第 {dates[0]} 日，训练 {len(history)} 行，最晚成熟 {history.maturity.max()}")
    changed = dev.copy()
    late = changed.maturity > FOLDS[1][0]
    changed.loc[late, "win"] = 1 - changed.loc[late, "win"]
    other, other_winner = lab.walk_forward(changed)

    def early(frame):
        return frame[frame.day < FOLDS[2][0]].sort_values(keys)[list(MODELS)]

    np.testing.assert_allclose(early(out), early(other), atol=1e-9, err_msg="提前读到第 657 日及以后的标签")
    alternate = check_metrics(lab, other)
    assert other_winner == min(MODELS, key=lambda m: alternate[m][0]), "扰动后也要按开发期择优"
    print("开发期逐行合并")
    dev_scores = report(lab, out)
    assert winner == min(MODELS, key=lambda m: dev_scores[m][0]), "按全体验证行 Brier 选型"
    print("开发期锁定", winner)
    if not test:
        print("写下模型、费用、排名和预期后再加 --test。")
        return
    assert dev.maturity.max() <= TEST[0]
    final = score(dev, panel(holdout=True), lab.fit_predict)
    check_fit(dev, final)
    expected = [FROZEN[s] for s in zip(final.x1, final.x2)]
    np.testing.assert_allclose(final[winner], expected, atol=1e-7, err_msg="与练习二冻结快照不符")
    print("留出期只报告，不改选择。冻结快照一致。")
    report(lab, final)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference", action="store_true")
    parser.add_argument("--test", action="store_true")
    args = parser.parse_args()
    if args.reference:
        if not Path(__file__).with_name("answers").joinpath("train.py").is_file():
            parser.error("请先解压含参考的版本，或不加 --reference 验收自己的代码")
        from answers import train
    else:
        import train
    try:
        main(train, args.test)
    except NotImplementedError as exc:
        raise SystemExit(f"待实现 · {exc}（编辑 practice/train.py 后重试）") from None
