"""项目 C　模型升级、固定覆盖率和延迟回退的离线演练。

执行 python3 projects/C.py。在当前工作目录的 results_C 中写入结果。
只用标准库。所有收益、特征、成本与漂移均为教学构造。
"""
import csv
import random
from itertools import product
from pathlib import Path
from statistics import mean

OUT = Path("results_C")
STATES = list(product((-1, 1), repeat=2))
MODELS = ("additive", "x1_only", "interaction", "tree")
COST = 1.0
THRESHOLD = (5 + COST) / 9
# 为使标签成熟，两个分界各留出一个调仓点。
TRAIN = list(range(1, 597, 5))         # 120 期，最后一次在第 602 日开盘离场
VALID = list(range(606, 802, 5))       # 40 期，最后一次在第 807 日开盘离场
TEST = list(range(811, 1107, 5))       # 60 期，最后一次在第 1112 日开盘离场
BATCH = 10                             # 10 个日期，每日固定筛出 2 个机会
GAP = 0.25                             # 演练预设，不在测试集调参


def simulate(seed=2027):
    """每期有四个一次性机会，四种特征状态各出现一次，资产编号随机对应。"""
    rng = random.Random(seed)
    data = {}
    for t in TRAIN + VALID + TEST:
        states = STATES[:]
        rng.shuffle(states)
        day = []
        for i, (x, z) in enumerate(states):
            # 只有生成器读到实验指定的变化时间，预测器不读取分段标签。
            if t < TEST[len(TEST)//2]:
                p = 0.80 if x == z else 0.40
            else:
                p = 0.43 if x == z else 0.37
            day.append(dict(day=t, entry=t+1, maturity=t+6, asset="ABCD"[i],
                            x1=x, x2=z, win=int(rng.random() < p)))
        data[t] = day
    return data


def fit(data, days, cutoff):
    """均衡设计的最小二乘。截距与各方向两两正交，直接用内积除以列长平方。"""
    train = [row for t in days for row in data[t]]
    for t in days:
        assert sorted((r["x1"], r["x2"]) for r in data[t]) == STATES
    assert max(r["maturity"] for r in train) <= cutoff
    b0 = mean(r["win"] for r in train)
    b1 = mean(r["win"]*r["x1"] for r in train)
    b2 = mean(r["win"]*r["x2"] for r in train)
    b12 = mean(r["win"]*r["x1"]*r["x2"] for r in train)
    forecasts = {}
    for x, z in STATES:
        # 固定按 x1 再按 x2 分裂的树。每个叶子预测历史成功率。
        leaf = mean(r["win"] for r in train if (r["x1"], r["x2"]) == (x, z))
        assert abs(leaf - (b0+b1*x+b2*z+b12*x*z)) < 1e-10
        values = dict(additive=b0+b1*x+b2*z, x1_only=b0+b1*x,
                      interaction=b0+b12*x*z, tree=leaf)
        forecasts[x, z] = {k: min(1.0, max(0.0, v)) for k, v in values.items()}
    return forecasts


def score(data, dates, forecasts):
    rows = []
    for t in dates:
        for r in data[t]:
            p = forecasts[r["x1"], r["x2"]]
            rows.append({**r, **p, "net_bp": 9*r["win"]-5-COST})
    return rows


def brier(rows, model):
    return mean((r[model]-r["win"])**2 for r in rows)


def replay(rows, model):
    """每期收盘前仅读已到期批次的结果。报警后不自动重启，继续纸面记录。"""
    waiting, alerts, batch, output = [], [], [], []
    paused = False
    by_day = {t: [] for t in TEST}
    for r in rows:
        by_day[r["day"]].append(r)
    for t, day in by_day.items():
        while waiting and waiting[0][0] <= t:
            maturity, ready = waiting.pop(0)
            assert all(r["maturity"] <= t for r in ready)
            gap = mean(r[model] - r["win"] for r in ready)
            pnl = mean(r["net_bp"] for r in ready)
            if not paused and gap >= GAP and pnl < 0:
                alerts.append((t, maturity, gap, pnl))
                paused = True
        assert len(day) == 4
        ranked = sorted(day, key=lambda r: (-r[model], r["asset"]))
        for i, r in enumerate(ranked):
            selected = int(i < 2)
            output.append({**r, "top_half": selected,
                           "threshold": int(r[model] > THRESHOLD),
                           "paused": int(paused), "monitored": selected*(not paused)})
            if selected:
                batch.append(r)
        if len(batch) == BATCH*2:
            waiting.append((max(r["maturity"] for r in batch), batch))
            batch = []
    return output, alerts


def policy_stats(rows, policy):
    # 每日四个独立名额，各占固定本金的 1/4，未选名额保留现金，不再分配。
    # random_half 使用均匀无放回选二的精确期望，每个名额入选概率均为 1/2。
    weights = [dict(all=1, random_half=0.5, top_half=r["top_half"],
                    threshold=r["threshold"], monitored=r["monitored"], cash=0)[policy]
               for r in rows]
    net = sum(w*r["net_bp"] for w, r in zip(weights, rows))
    return dict(coverage=mean(weights), bp_per_trade=net/sum(weights) if sum(weights) else "",
                bp_per_opportunity=net/len(rows))


def write_csv(name, records):
    with (OUT/name).open("w", encoding="utf-8", newline="") as stream:
        out = csv.DictWriter(stream, fieldnames=list(records[0]))
        out.writeheader()
        out.writerows(records)


def main():
    data = simulate()
    forecasts = fit(data, TRAIN, VALID[0])
    valid = score(data, VALID, forecasts)
    assert max(r["maturity"] for r in valid) <= TEST[0]
    winner = min(MODELS, key=lambda m: brier(valid, m))
    # 故意不重拟合，锁定验证期用过的每个预测函数。除回退演练外，测试只用于评分。
    raw = score(data, TEST, forecasts)
    rows, alerts = replay(raw, winner)

    # 翻转尚未到期的标签，检验历史仓位不变。
    cutoff = TEST[43]
    modified = [{**r, "win": 1-r["win"], "net_bp": 9*(1-r["win"])-5-COST}
                if r["maturity"] > cutoff else r for r in raw]
    alt, _ = replay(modified, winner)
    assert [r["monitored"] for r in alt if r["day"] <= cutoff] == [
        r["monitored"] for r in rows if r["day"] <= cutoff]
    for t in TEST:
        assert sum(r["top_half"] for r in rows if r["day"] == t) == 2
    assert policy_stats(rows, "top_half")["coverage"] == 0.5
    assert abs(policy_stats(rows, "random_half")["bp_per_opportunity"]
               - policy_stats(rows, "all")["bp_per_opportunity"]/2) < 1e-10

    mid = TEST[len(TEST)//2]
    groups = {"validation": valid, "test": rows,
              "first_half": [r for r in rows if r["day"] < mid],
              "second_half": [r for r in rows if r["day"] >= mid]}
    metrics, calibration = [], []
    for phase, sample in groups.items():
        for model in MODELS:
            metrics.append(dict(phase=phase, model=model, policy="forecast",
                                brier=brier(sample, model), coverage="",
                                bp_per_trade="", bp_per_opportunity=""))
        if phase == "validation":
            continue
        for policy in ("all", "random_half", "top_half", "threshold", "monitored", "cash"):
            metrics.append(dict(phase=phase, model=winner, policy=policy, brier="",
                                **policy_stats(sample, policy)))
        for chosen in (1, 0):
            group = [r for r in sample if r["top_half"] == chosen]
            calibration.append(dict(phase=phase, top_half=chosen, n=len(group),
                                    forecast=mean(r[winner] for r in group),
                                    observed=mean(r["win"] for r in group),
                                    avg_net_bp=mean(r["net_bp"] for r in group)))

    OUT.mkdir(exist_ok=True)
    write_csv("predictions.csv", rows)
    write_csv("metrics.csv", metrics)
    write_csv("reliability.csv", calibration)

    def net(phase, policy):
        return policy_stats(groups[phase], policy)["bp_per_opportunity"]

    status = "未触发，仍须复核未到期批次。"
    if alerts:
        t, maturity, gap, pnl = alerts[0]
        status = (f"第 {t} 日收盘起暂停。触发批次最后标签在第 {maturity} 日开盘成熟，"
                  f"平均高估 {gap:.1%}，每笔净损益 {pnl:.2f} bp。")
    memo = f"""# 项目 C · 是否采用交互模型

**建议**　只把本次实验当成模型评估和风险回退演练。保留简单基准，不凭这份模拟结果上线。

## 试验如何隔离

每五个交易日打分一次，每期四个机会。信号日 t 收盘可见两列特征，次日开盘入场，第 t+6 日开盘离场。
每笔赢 4 bp 或亏 5 bp，往返费用 1 bp，按固定本金计算，空仓名额损益为零。
训练用第 1 至 596 日的 120 个信号日，验证用第 606 至 801 日的 40 个信号日。
按验证期 Brier 分数最低选择 {winner}，保留原训练权重。第 811 至 1106 日共 60 个测试信号日，最后一个标签在第 1112 日成熟。

加性模型 additive 与只用第一列的 x1_only 比较第二列主效应。
interaction 只看两列是否同号，tree 固定两层切分，允许四种状态各有成功率。
在这个均衡的二元设计下，四叶树与包含两列主效应及乘积的线性模型等价。
测试期 Brier 分数，additive 为 {brier(rows, "additive"):.4f}，冻结模型为 {brier(rows, winner):.4f}。分数越低越好。

## 决策与反例

同样覆盖 50%，前两名规则每次机会 {net("test","top_half"):.3f} bp，
均匀随机抽两个的期望为 {net("test","random_half"):.3f} bp。另列概率超过 2/3 才交易的规则，允许名额空缺。
前后半段按生成时预设的环境变化分组，固定前两名规则分别为 {net("first_half","top_half"):.3f} 与 {net("second_half","top_half"):.3f} bp。
该分段仅用于事后诊断，模型和报警规则都不读取变化日期。

每 10 个信号日预先组成一个不重叠的监控批次，累计 20 个纸面入选机会。
等最后一笔标签到期，若平均预测比实际高至少 25 个百分点，且每笔平均净损益为负，就从本次决策开始回退空仓。
{status} 回退规则在整个测试期每次机会 {net("test","monitored"):.3f} bp。
暂停后仍保留纸面预测供核查，最后尚未成熟的批次不参与过去的决定。

## 读表

predictions.csv 列出逐笔纸面损益、各模型预报和选择标志。
metrics.csv 按阶段列出预测损失和策略结果，单笔收益在无成交时留空。
reliability.csv 对比入选与未入选组的预报、实际频率和样本数。

两列特征为模拟状态，同号与异号的获胜概率从 80% 和 40% 变成 43% 和 37%。
跳过的机会也有完整纸面标签。真实成交反事实、费用变化、容量、资产间依赖和报警误报率均未验证。
实际评审还要在独立时期测量配对损失差与成本后不确定性，并预先约定恢复条件。
"""
    (OUT/"decision.md").write_text(memo, encoding="utf-8")
    print(memo)


if __name__ == "__main__":
    main()
