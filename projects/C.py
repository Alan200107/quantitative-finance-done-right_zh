"""项目 C　模型升级、固定覆盖率和延迟回退的离线演练。

执行 python3 projects/C.py。在当前工作目录的 results_C 中写入结果。
只用标准库。所有收益、特征、成本与漂移均为教学构造。
"""
import csv
import random
from itertools import product
from math import fsum
from pathlib import Path
from statistics import mean

OUT = Path("results_C")
STATES = list(product((-1, 1), repeat=2))
MODELS = ("additive", "interaction", "tree")
COST = 1.0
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
        values = dict(additive=b0+b1*x+b2*z, interaction=b0+b12*x*z, tree=leaf)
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
    by_day = {}
    for r in rows:
        by_day.setdefault(r["day"], []).append(r)
    for t, day in sorted(by_day.items()):
        if len(day) != 4 or {r["asset"] for r in day} != set("ABCD"):
            raise ValueError(f"第 {t} 日应有 A、B、C、D 各一笔，检查重复或漏行")
        if any(r[model] is None or not 0 <= r[model] <= 1 for r in day):
            raise ValueError(f"第 {t} 日的预报须为 0 到 1 之间的概率")
        while waiting and waiting[0][0] <= t:
            maturity, ready = waiting.pop(0)
            assert all(r["maturity"] <= t for r in ready)
            # 20 笔高估 5 胜恰好过线。先用 fsum 加总概率，避免逐笔相减后漏掉边界。
            predicted = fsum(r[model] for r in ready)
            wins = sum(r["win"] for r in ready)
            pnl = mean(r["net_bp"] for r in ready)
            if not paused and predicted >= wins + GAP*len(ready) and pnl < 0:
                gap = (predicted - wins)/len(ready)
                alerts.append((t, maturity, gap, pnl))
                paused = True
        ranked = sorted(day, key=lambda r: (-r[model], r["asset"]))
        for i, r in enumerate(ranked):
            selected = int(i < 2)
            output.append({**r, "top_half": selected,
                           "paused": int(paused), "monitored": selected*(not paused)})
            if selected:
                batch.append(r)
        if len(batch) == BATCH*2:
            waiting.append((max(r["maturity"] for r in batch), batch))
            batch = []
    return output, alerts


def check_timing():
    # 复刻第四批的日历。前 18 笔赢 11 笔，只改变第 1012 日才揭晓的一笔。
    # 预报 84% 时，11/20 会触发暂停，12/20 不会。两条路径在第 1011 日仍须一致。
    for last_win, expected in [(0, 0), (1, 2)]:
        trial = []
        wins_by_day = [2]*5 + [1, 0, 0, 0, last_win, 0, 0]
        for t, wins in zip(range(961, 1017, 5), wins_by_day):
            for i, asset in enumerate("ABCD"):  # 同分时 A、B 入选
                win = int(i < wins)
                trial.append(dict(day=t, maturity=t+6, asset=asset, forecast=0.84,
                                  win=win, net_bp=9*win-5-COST))
        rows, _ = replay(trial, "forecast")
        assert sum(r["monitored"] for r in rows if r["day"] == 1011) == 2
        assert sum(r["monitored"] for r in rows if r["day"] == 1016) == expected


def policy_stats(rows, policy):
    # 每日四个独立名额，各占固定本金的 1/4，未选名额保留现金，不再分配。
    # random_half 使用均匀无放回选二的精确期望，每个名额入选概率均为 1/2。
    fixed = {"all": 1, "random_half": 0.5, "cash": 0}
    weights = [fixed[policy] if policy in fixed else r[policy] for r in rows]
    net = sum(w*r["net_bp"] for w, r in zip(weights, rows))
    return dict(coverage=mean(weights), bp_per_trade=net/sum(weights) if sum(weights) else "",
                bp_per_opportunity=net/len(rows))


def write_csv(name, records):
    with (OUT/name).open("w", encoding="utf-8", newline="") as stream:
        out = csv.DictWriter(stream, fieldnames=list(records[0]))
        out.writeheader()
        out.writerows(records)


def main():
    check_timing()
    data = simulate()
    forecasts = fit(data, TRAIN, VALID[0])
    valid = score(data, VALID, forecasts)
    assert max(r["maturity"] for r in valid) <= TEST[0]
    winner = min(MODELS, key=lambda m: brier(valid, m))
    # 故意不重拟合，锁定验证期用过的每个预测函数。除回退演练外，测试只用于评分。
    raw = score(data, TEST, forecasts)
    rows, alerts = replay(raw, winner)

    for t in TEST:
        assert sum(r["top_half"] for r in rows if r["day"] == t) == 2
    policies = ("all", "random_half", "top_half", "monitored", "cash")
    stats = {p: policy_stats(rows, p) for p in policies}
    net = {p: s["bp_per_opportunity"] for p, s in stats.items()}
    assert stats["top_half"]["coverage"] == stats["random_half"]["coverage"] == 0.5
    assert abs(net["random_half"] - net["all"]/2) < 1e-10

    metrics = [dict(phase=phase, model=m, policy="forecast", brier=brier(sample, m),
                    coverage="", bp_per_trade="", bp_per_opportunity="")
               for phase, sample in [("validation", valid), ("test", rows)] for m in MODELS]
    for p in policies:
        metrics.append(dict(phase="test", model=winner, policy=p, brier="", **stats[p]))
    calibration = []
    for chosen in (1, 0):
        group = [r for r in rows if r["top_half"] == chosen]
        calibration.append(dict(phase="test", top_half=chosen, n=len(group),
                                forecast=mean(r[winner] for r in group),
                                observed=mean(r["win"] for r in group),
                                avg_net_bp=mean(r["net_bp"] for r in group)))

    OUT.mkdir(exist_ok=True)
    write_csv("predictions.csv", rows)
    write_csv("metrics.csv", metrics)
    write_csv("reliability.csv", calibration)

    status = "未触发，仍须复核未到期批次。"
    if alerts:
        t, maturity, gap, pnl = alerts[0]
        status = (f"第 {t} 日收盘起暂停。触发批次最后标签在第 {maturity} 日开盘成熟，"
                  f"平均高估 {gap:.1%}，每笔净损益 {pnl:.2f} bp。")
    memo = f"""# 项目 C · 是否采用交互模型

**建议**　保留简单基准，不凭这份模拟结果上线。

## 试验如何隔离

每五个交易日打分一次，每期四个机会。信号日 t 收盘决策，次日开盘入场，第 t+6 日开盘离场。
训练、验证和测试各用 120、40、60 个信号日，分界处留出标签成熟的时间。
按验证期 Brier 分数最低选择 {winner}，冻结训练权重。测试期 additive 得 {brier(rows, "additive"):.4f}，{winner} 得 {brier(rows, winner):.4f}，分数越低越好。

## 决策与反例

每笔赢 4 bp 或亏 5 bp，往返费用 {COST:g} bp，空仓记零。按全部 240 个机会计算均值。
同样覆盖 50%，每日前两名每次机会 {net["top_half"]:.4f} bp，随机抽两个的期望为 {net["random_half"]:.5f} bp。

每 10 个信号日预先组成一个不重叠的监控批次，累计 20 个纸面入选机会。
等最后一笔标签到期，若平均预测比实际高至少 25 个百分点，且每笔平均净损益为负，就从本次决策开始回退空仓。
{status}
回退后全期每次机会 {net["monitored"]:.3f} bp，覆盖率降至 {stats["monitored"]["coverage"]:.1%}。暂停后仍保留纸面预测。

## 读表

predictions.csv 的 top_half 标记纸面入选，monitored 标记实际执行。
metrics.csv 列出验证与测试损失、测试期策略结果。reliability.csv 按纸面入选与否汇总测试期预报和实际频率。

模拟器在测试中途将同号与异号的胜率从 80% 和 40% 调到 43% 和 37%。监控器不知道变化日期。
跳过的机会也有纸面标签。真实成交、容量和误报率仍需验证，实盘前还须约定恢复条件。
"""
    (OUT/"decision.md").write_text(memo, encoding="utf-8")
    print("已导出预测与指标。请先复核 results_C/predictions.csv，再打开 decision.md。")


if __name__ == "__main__":
    main()
