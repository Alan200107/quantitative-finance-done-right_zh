"""练习二公开验算与配对试验。仅最终评价器知道模拟突变日。"""
import argparse
from pathlib import Path
from statistics import mean

import numpy as np

from cases import TEST, paper

if not __debug__:
    raise SystemExit("验收需要断言，请取消 -O 或 PYTHONOPTIMIZE 后重试")


def check_timing(lab):
    # 与原项目 C 同一对反例。第 1006 日一笔的结果要到第 1012 日才知道。
    sample = paper().query("961 <= day <= 1016").copy()
    sample["p"] = 0.84
    sample["chosen"] = sample.asset.isin(["A", "B"])
    sample["win"] = ((sample.day < 986) | ((sample.day == 986) & (sample.asset == "A"))).astype(int)
    changed = sample.copy()
    changed.loc[(changed.day == 1006) & (changed.asset == "A"), "win"] = 1
    for book, expected in [(sample, 1016), (changed, None)]:
        assert lab.replay(book[book.day <= 1011]) is None, "整批标签还未揭晓"
        assert lab.replay(book) == expected, "检查停机边界、批次及未入选行"
    # 成熟等于决策日时也可用；恰好高估 25 个百分点，净损益为负。
    edge = sample.copy()
    edge.loc[edge.day == 986, "win"] = 0
    edge["p"] = .75
    edge.loc[edge.day == 1006, "maturity"] = 1011
    assert lab.replay(edge) == 1011
    edge["p"] = 1.0
    edge.loc[edge.day <= 991, "win"] = 1
    assert lab.replay(edge) is None, "高估但净额非负"
    # 7 个预期胜场与 2 个实际胜场，相差恰好 5。再往下调一点就不应触发。
    edge = sample.copy()
    edge["win"] = (edge.day == 961).astype(int)
    for p, expected in [(0.35, 1016), (0.35 - 1e-8, None)]:
        edge["p"] = p
        assert lab.replay(edge) == expected, "核对高估恰好 25 个百分点及略低于门槛的两侧"
    np.testing.assert_allclose(lab.impact(sample, 1016), [22/48, (11*3-13*6)/48, (11*3-11*6)/48])
    np.testing.assert_allclose(lab.impact(sample, None), [.5, -45/48, -45/48])


def check_path(lab):
    book = paper()
    assert lab.calibration(book, 816, True) is None, "空组不能报零命中率"
    for cutoff in [817, 961, 1112]:
        for chosen in [True, False]:
            pairs = [(r.p, r.win) for r in book.itertuples()
                     if r.chosen == chosen and r.maturity <= cutoff]
            expected = (len(pairs), mean(p for p, _ in pairs), mean(y for _, y in pairs),
                        mean((p-y)**2 for p, y in pairs))
            got = lab.calibration(book, cutoff, chosen)
            np.testing.assert_allclose(got, expected, err_msg=f"截止 {cutoff}，入选 {chosen}")
            n, p, hit, loss = got
            print(f"{cutoff}  入选 {chosen!s:5}  n={n:3}  预报 {p:.4%}  命中 {hit:.4%}  Brier {loss:.8f}")
    check_timing(lab)
    stop = lab.replay(book)

    def observed(day, asof):
        return day if day is not None and day <= asof else None

    for t in TEST:
        changed = book.copy()
        late = changed.maturity > t
        changed.loc[late, "win"] = 1 - changed.loc[late, "win"]
        other = lab.replay(changed)
        assert observed(stop, t) == observed(other, t), f"第 {t} 日决策受未到期结果影响"
    coverage, always, live = lab.impact(book, stop)
    audit(book, stop, (coverage, always, live))
    print(f"首次暂停 {stop}  覆盖 {coverage:.4%}  不停 {always:+.5f}  停机 {live:+.5f} bp/机会")


def audit(book, stop, stats):
    """全期事后点数，独立复核冻结快照下的时点和损益。只适用于标准六批日历。"""
    wins = book.win[book.chosen].to_numpy()
    counts = wins.reshape(6, 20).sum(axis=1)
    # 此快照的两个入选概率固定，故每批允许的最大胜数也是固定的。
    expected = next((TEST[11+10*i] for i, k in enumerate(counts[:5]) if k <= 11), None)
    assert stop == expected, f"按批次胜数复核暂停日，六批胜数为 {counts}"
    size = 120 if stop is None else 2*TEST.index(stop)
    total = np.cumsum(np.where(wins, 3, -6))
    np.testing.assert_allclose(stats, [size/240, total[-1]/240, total[size-1]/240])


def avg(values):
    return f"{mean(values):.5f}" if values else "无样本"


def study(lab):
    # 只有在 replay 完成之后，才用真相给这次决策归类。最后一批在窗口外才结算。
    seeds = range(3000, 4000)
    change = TEST[30]
    decisions = [TEST[i] for i in (11, 21, 31, 41, 51)]
    false_losses, delays, early, misses = [], [], 0, 0
    stable_diff, drift_diff, delay_cost, miss_cost = [], [], [], []
    for seed in seeds:
        stable, shift = paper(seed, drift=False), paper(seed)
        a, b = lab.replay(stable), lab.replay(shift)
        assert all(t is None or t in decisions for t in (a, b)), "检查标签到期日和调仓日"
        assert a == b or (a not in decisions[:3] and b not in decisions[:3]), "前 3 批不应分叉"
        coverage, base, live = lab.impact(stable, a)
        audit(stable, a, (coverage, base, live))
        stable_diff.append(live - base)
        if a is not None:
            false_losses.append(base - live)
        coverage, base, live = lab.impact(shift, b)
        audit(shift, b, (coverage, base, live))
        drift_diff.append(live - base)
        _, _, oracle = lab.impact(shift, change)
        if b in decisions[:3]:
            early += 1
        elif b is None:
            misses += 1
            miss_cost.append(oracle - live)
        else:
            delays.append(b - change)
            delay_cost.append(oracle - live)

    print(f"配对路径 {len(seeds)}  稳定误停 {len(false_losses)}  误停条件损失 {avg(false_losses)}")
    print(f"突变前批次误停 {early}  检出 {len(delays)}  窗内漏报 {misses}  检出平均延迟 {avg(delays)} 交易日")
    print(f"相对已知变化日即停，延迟条件损失 {avg(delay_cost)}  漏报条件损失 {avg(miss_cost)}")
    print(f"全样本停机减不停机，稳定 {mean(stable_diff):+.5f}  突变 {mean(drift_diff):+.5f} bp/机会")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reference", action="store_true")
    args = parser.parse_args()
    if args.reference:
        if not Path(__file__).with_name("answers").joinpath("monitor.py").is_file():
            parser.error("请先解压含参考的版本，或不加 --reference 验收自己的代码")
        from answers import monitor
    else:
        import monitor
    try:
        check_path(monitor)
        study(monitor)
    except NotImplementedError as exc:
        raise SystemExit(f"待实现 · {exc}（编辑 practice/monitor.py 后重试）") from None
