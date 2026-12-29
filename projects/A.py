"""项目 A。运行 python3 A.py，在当前工作目录生成 results_A/。

只用标准库，所有价格均为教学模拟。先用 python3 A.py --dev 生成开发期账本，
冻结方案后再跑全程。可用 python3 A.py --check 只跑自检。
研究顺序为冻结规则、生成面板、按时点打分、独立记账、揭示评估结果。
"""
import argparse
import csv
import json
import math
from pathlib import Path
from random import Random
from statistics import mean

SEED, DAYS, START, TEST = 2027, 637, 20, 320
HOLD, FEE, SLIP, BORROW = 5, 0.5, 1.0, 0.1  # 费率均用 bp，每天按期初空头名义计借券费
SECTORS = "ABCD"
ASSETS = [f"{sector}{i}" for sector in SECTORS for i in range(5)]
OUT = Path("results_A")
END = DAYS - HOLD - 2  # 最后一个有完整标签的决策日
DEV = list(range(START, TEST-HOLD, HOLD))  # 最晚退出不晚于第 TEST 日开盘
OOS = list(range(TEST, END+1, HOLD))
BPS = 10000
DRAWDOWN_LIMIT = 0.15
N_SHUFFLE = 100


def synthetic(days=DAYS):
    """固定成分行业，D4 在第 45 日上市，B2 第 340 日收盘价晚到一天。"""
    rng = Random(SEED)
    last = {a: 100.0 for a in ASSETS}
    moves = dict.fromkeys(ASSETS, 0.0)
    rows = []
    for t in range(days):
        market = rng.gauss(0, 0.004)
        industry = {s: rng.gauss(0, 0.005) for s in SECTORS}
        for a in ASSETS:
            if a == "D4" and t < 45:
                continue
            opening = last[a] * math.exp(rng.gauss(0, 0.002))
            moves[a] = 0.08*moves[a] + rng.gauss(0, 0.009)
            last[a] = opening * math.exp(market + industry[a[0]] + moves[a])
            released = t + int(a == "B2" and t == 340)
            rows.append((t, a, opening, last[a], released))
    return rows


def panel(rows):
    prices = {}
    for t, a, op, cl, released in rows:
        if (t, a) in prices:
            raise ValueError(f"重复记录 {t} {a}")
        if not (0 < op < math.inf and 0 < cl < math.inf and released >= t):
            raise ValueError("非法价格或发布时间")
        prices[t, a] = op, cl, released
    return prices


def scores(p, t):
    """返回决策时可见的端点总回报。两个端点均存在即可，模拟中无股息和拆分。"""
    z = {}
    for a in ASSETS:
        first, last = p.get((t-20, a)), p.get((t, a))
        if first and last and max(first[2], last[2]) <= t:
            z[a] = last[1]/first[1]-1
    return z


def groups(z):
    return [[a for a in z if a[0] == s] for s in SECTORS
            if sum(a[0] == s for a in z) >= 2]


def weights(z, neutral=True, rng=None):
    """同分以代码升序排在前，首名做空、末名做多。全组同分时保留该组预算。"""
    w = dict.fromkeys(ASSETS, 0.0)
    buckets = groups(z)
    if not buckets:
        return w
    k = len(buckets)
    use = [a for g in buckets for a in g]
    ranked = {}
    for g in buckets:
        values = [z[a] for a in g]
        if rng is not None:
            rng.shuffle(values)
        ranked.update(zip(g, values))
    active = [g for g in buckets if len({z[a] for a in g}) > 1]
    if not active:
        return w
    for g in active if neutral else [use]:
        order = sorted(g, key=lambda a: (ranked[a], a))
        n = 1 if neutral else len(active)
        for a, b in zip(order[:n], order[-n:]):
            w[a], w[b] = -1/k, 1/k
    assert abs(sum(w.values())) < 1e-10 and sum(map(abs, w.values())) <= 2.000001
    if neutral:
        assert all(abs(sum(w[a] for a in g)) < 1e-10 for g in buckets)
    return w


def rank_ic(x, y):
    def ranks(v):
        order = sorted(v)
        # 每天至多 20 行，直接数平均秩便于白板核对。
        return [order.index(a) + (order.count(a)+1)/2 for a in v]
    if len(x) != len(y):
        raise ValueError("配对数量不符")
    if min(len(set(x)), len(set(y))) < 2:
        return None
    m = (len(x)+1)/2
    a, b = ([r-m for r in ranks(v)] for v in (x, y))
    return sum(i*j for i, j in zip(a, b))/math.sqrt(sum(i*i for i in a)*sum(j*j for j in b))


def day_report(p, t):
    z = scores(p, t)
    by_sector = groups(z)
    ids = [a for g in by_sector for a in g]
    # 未来收益只供评价。缺成交价立即报错，绝不按未来可得性重新选股。
    y = {a: (p[t+6, a][0]/p[t+1, a][0]-1)*BPS for a in ids}
    def ic(g):
        return rank_ic([z[a] for a in g], [y[a] for a in g])
    valid = [ic(g) for g in by_sector if ic(g) is not None]
    def spread(neutral):
        w = weights(z, neutral)
        return sum(w[a]*y[a] for a in ids)
    label = "test" if t >= TEST else ("dev" if t+6 <= TEST else "purged")
    return [t, t+1, t+6, label, len(ids), " ".join(sorted(set(ASSETS)-set(ids))),
            ic(ids), mean(valid) if valid else None, spread(True), spread(False)]


def simulate(p, dates, neutral=True, fee_mult=1, rng=None, positions=None):
    """各段独立空仓启动，按开盘基准价理想等额成交，最后一次退出也收费。"""
    nav, cash, shares = 1_000_000.0, 1_000_000.0, {}
    ledger = []
    for i, t in enumerate(dates):
        if i and t != dates[i-1]+HOLD:
            raise ValueError("调仓点应正好相隔五个交易日")
        z = scores(p, t)
        w = weights(z, neutral, rng)
        old_nav, initial_cash = nav, cash
        gross = turnover = liquidation = short = 0.0
        new = {}
        last_period = i == len(dates)-1
        for a in ASSETS:
            if not w[a] and not shares.get(a):
                continue
            entry, exit_price = p[t+1, a][0], p[t+6, a][0]
            old_units = shares.get(a, 0)
            before = old_units*entry
            target = old_nav*w[a]
            units = target/entry
            delta = target-before
            cash -= delta
            gross += units*(exit_price-entry)
            turnover += abs(delta)
            short += max(0, -target)
            new[a] = units
            if last_period:
                cash += units*exit_price
                liquidation += abs(units*exit_price)
            if positions is not None:
                positions.append([t, a, z.get(a), entry, exit_price, before/old_nav, w[a],
                                  old_units, units, delta, -units if last_period else 0])
        cost = (turnover+liquidation)*(FEE+SLIP)*fee_mult/BPS
        borrow = short*BORROW*HOLD/BPS
        cash -= cost+borrow
        shares = {} if last_period else new
        nav = cash + sum(q*p[t+6, a][0] for a, q in shares.items())
        assert math.isclose(nav, old_nav+gross-cost-borrow, abs_tol=1e-6)
        if nav <= 0:
            raise ValueError("账户净值非正")
        exposure = {f"sector_{s}": sum(w[a] for a in w if a[0] == s) for s in SECTORS}
        ledger.append(dict(signal_day=t, entry=t+1, exit=t+6, initial_nav=old_nav,
                           target_net=sum(w.values()), target_gross=sum(map(abs, w.values())),
                           **exposure,
                           initial_cash=initial_cash, turnover=(turnover+liquidation)/old_nav,
                           exit_turnover=liquidation/old_nav, gross_bp=gross/old_nav*BPS,
                           trading_bp=cost/old_nav*BPS, borrow_bp=borrow/old_nav*BPS,
                           net_bp=(nav/old_nav-1)*BPS, end_cash=cash, end_nav=nav))
    return ledger


def series(rows):
    return [r["net_bp"] for r in rows]


def drawdown(rows):
    peak, worst = rows[0]["initial_nav"], 0
    for row in rows:
        peak = max(peak, row["end_nav"])
        worst = max(worst, 1-row["end_nav"]/peak)
    return worst


def interval(values, block=4):
    """循环分块 bootstrap。区间用于演练，前提是序列近似平稳、相关会衰减。"""
    rng = Random(SEED+1)
    means = []
    n = len(values)
    for _ in range(1000):
        sample = []
        while len(sample) < n:
            start = rng.randrange(n)
            sample.extend(values[(start+j) % n] for j in range(block))
        means.append(sum(sample[:n])/n)
    means.sort()
    return means[24], means[974]


def dump(folder, name, columns, rows):
    with (folder/name).open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(columns)
        writer.writerows(rows)


def checks(rows, p):
    assert max(DEV)+6 <= TEST < min(OOS)+1
    assert rank_ic([3, 1, -1, -3], [1, 3, -3, -1]) == 0.6
    assert rank_ic([1, 1], [2, 3]) is None
    assert "D4" not in scores(p, 64) and "D4" in scores(p, 65)
    assert "B2" not in scores(p, 340) and "B2" in scores(p, 360)
    try:
        panel(rows+[rows[0]])
    except ValueError:
        pass
    else:
        raise AssertionError("重复行未拦截")
    assert not any(weights({"A1": 1, "A2": 1}).values())
    changed = p.copy()
    changed[TEST+1, "A1"] = 0.01, 900000, TEST+1
    assert scores(changed, TEST) == scores(p, TEST)
    assert weights(scores(changed, TEST)) == weights(scores(p, TEST))
    assert simulate(changed, DEV) == simulate(p, DEV)
    one, two = (simulate(p, DEV[:2], fee_mult=k) for k in (1, 2))
    assert math.isclose(2*one[0]["trading_bp"], two[0]["trading_bp"])
    assert math.isclose(one[0]["net_bp"]-two[0]["net_bp"], one[0]["trading_bp"], abs_tol=1e-8)
    assert one[-1]["end_cash"] == one[-1]["end_nav"]
    assert interval(series(one), 1) == interval(series(one), 1)
    assert all(one[0][f"sector_{s}"] == 0 for s in SECTORS)
    fixture = {"A0": 3, "A1": 1, "B0": -1, "B1": -3}
    assert [weights(fixture)[a] for a in fixture] == [0.5, -0.5, 0.5, -0.5]
    assert [weights(fixture, False)[a] for a in fixture] == [0.5, 0.5, -0.5, -0.5]
    assert weights(fixture, rng=Random(17)) == weights(fixture, rng=Random(17))


def main(check_only=False, dev_only=False):
    # 参数在揭示测试结果前确定。示范回测不构成真正隔离的外部盲测。
    config = dict(seed=SEED, days=DAYS, version="A01", hold=HOLD, lookback=20,
                  test_start=TEST, last_signal=END, fee_bp=FEE, slippage_bp=SLIP,
                  borrow_bp_day=BORROW, shuffle_runs=N_SHUFFLE, max_drawdown=DRAWDOWN_LIMIT,
                  confidence_blocks=[2, 4, 8], confidence_repeats=1000)
    # 开发模式在首个测试信号日之前截断，不生成该日及以后的行情或标签。
    folder = Path("results_A_dev") if dev_only else OUT
    if dev_only:
        config.update(days=TEST, last_signal=TEST-HOLD-2, dev_only=True)
    rows = synthetic(config["days"])
    p = panel(rows)
    if not dev_only:
        checks(rows, p)
    if check_only:
        print("A 自检通过")
        return
    folder.mkdir(exist_ok=True)
    (folder/"config.json").write_text(json.dumps(config, indent=2)+"\n", encoding="utf-8")
    dump(folder, "market.csv", ["day", "asset", "open", "close", "close_available_day"], rows)
    dump(folder, "daily_ic.csv", ["signal_day", "entry", "exit", "split", "n", "excluded",
                           "rank_ic", "mean_sector_ic", "sector_spread_bp", "global_spread_bp"],
         [day_report(p, t) for t in range(START, config["last_signal"]+1)])
    ledger_rows, position_rows, results = [], [], {}
    phases = [("dev", DEV)] if dev_only else [("dev", DEV), ("test", OOS)]
    for split, dates in phases:
        for label, neutral, factor in [("sector", True, 1), ("global", False, 1),
                                       ("double", True, 2)]:
            positions = []
            run = simulate(p, dates, neutral, factor, positions=positions)
            results[split, label] = run
            ledger_rows += [[split, label, *r.values()] for r in run]
            position_rows += [[split, label, *row] for row in positions]
    dump(folder, "ledger.csv", ["split", "rule", *results["dev", "sector"][0]], ledger_rows)
    dump(folder, "positions.csv", ["split", "rule", "signal_day", "asset", "score", "entry", "exit",
                           "weight_before", "target", "old_shares", "new_shares",
                           "traded_cash_signed", "liquidation_shares"], position_rows)
    if dev_only:
        print(f"已导出 {len(DEV)} 个开发期持有区间到 {folder}。请先核账并冻结方案。")
        return
    candidate, base, stress = [results["test", name] for name in ("sector", "global", "double")]
    assert [r["entry"] for r in candidate] == [r["entry"] for r in base]
    net = series(candidate)
    diff = [a-b for a, b in zip(net, series(base))]
    null = []
    for j in range(N_SHUFFLE):
        shuffled = simulate(p, OOS, rng=Random(SEED+2+j))
        null.append((j, mean(series(shuffled)), mean(r["turnover"] for r in shuffled)))
    dump(folder, "shuffle.csv", ["run", "mean_net_bp", "mean_turnover"], null)
    sorted_null = sorted(row[1] for row in null)
    def fmt(v, k=4):
        lo, hi = interval(v, k)
        return f"{mean(v):+.2f} [{lo:+.2f}, {hi:+.2f}]"
    def summary(run):
        return (f"{fmt(series(run))} | {mean(r['turnover'] for r in run):.3f} | "
                f"{drawdown(run):.2%}")
    lo, hi = interval(net)
    if drawdown(candidate) > DRAWDOWN_LIMIT:
        status = "期末抽样回撤越过风险上限，先复核仓位风险"
    elif hi <= 0:
        status = "净贡献区间上限未超过零，停止当前教学版本"
    elif lo <= 0:
        status = "区间包含零，暂不确认正净贡献"
    else:
        status = "模拟结果达到初筛线，下一步用独立历史数据核查可执行性"
    report = f"""# A01 模拟评审

**建议**　{status}。本次只有合成数据，结论限于流程验证。

**主比较**　样本外共 {len(OOS)} 个不重叠五日持有期。表中净额是相对无息现金的每期算术均值（bp），方括号为循环分块重采样的近似 95% 区间。换手按买卖金额合计，回撤只看持有期末。

| 规则 | 净额与区间 | 平均换手 | 最大回撤 |
|---|---:|---:|---:|
| 空仓 | 0 | 0 | 0 |
| 行业内 | {summary(candidate)} |
| 不分行业 | {summary(base)} |
| 行业内，双倍成交费与滑点 | {summary(stress)} |

**配对净差**　行业内减全市场为 {fmt(diff)} bp。先按同一持有期相减，再以四期为块重采样。主比较的块长改成二期与八期时分别为 {fmt(net, 2)} 和 {fmt(net, 8)} bp。区间依赖近似平稳和弱依赖假设，短样本下只作精度诊断。

**负对照**　每个调仓日仅在同行内打乱分数，重算仓位与成本。{N_SHUFFLE} 次打乱后，平均净额从小到大的第 5 项和第 95 项为 {sorted_null[4]:.2f} 和 {sorted_null[94]:.2f} bp。打乱还会改变换手，不能直接当成正式显著性检验。请对照 shuffle.csv 的换手解释差异。

**最大不确定性**　等额开盘成交、借券和滑点均为假设。决策线要求主比较区间下限高于零且期末抽样回撤不超过 {DRAWDOWN_LIMIT:.0%}。即使通过也要核查真实数据时点、开盘流动性和盘中风险。在这组已看过的路径上改参数只能算探索。
"""
    (OUT/"decision.md").write_text(report, encoding="utf-8")
    (OUT/"data_contract.md").write_text(f"""# 数据与执行约定

- market.csv 的 day 是从零起的模拟交易日序，asset 首字母是固定行业。D4 在第 45 日上市，B2 在第 340 日的收盘价延迟一天。无分红、拆分、退市或停牌。资料缺失时不补零。
- 收盘后用已发布的当日和 20 日前收盘价计算总回报。每日标签用次日开盘至第六日开盘，最后决策日为 {END}。daily_ic.csv 的 purged 行标签跨过冻结点，仅作排错，不用于训练。
- 行业内各多最高、空最低，每侧名义各一倍，按合格行业等分。全市场选相同数量。升序排序，同分按资产代码排。行业内全同分时该组空置。positions.csv 只列旧仓或新仓非零的资产，空白分数表示退出时该资产不在当日信号池。
- 每隔五日换仓，首笔按第 {START} 日的信号开仓。开发段和测试段独立以 100 万启动并在各段末平仓。测试段从第 {TEST} 日收盘后开始，开发段未成熟标签不进入开发账本。目标按调仓前净值计算，允许分数股并假设开盘等额成交。缺少必要开盘价将终止，禁止按未来可成交性重选。
- 成交按实际调仓额的 {FEE} bp 费用加 {SLIP} bp 滑点计入现金。double 只翻倍这两项。每个持有期按期初空头名义收每日 {BORROW} bp 借券费，借券完全可得，现金利息与融资率均设为零。最后一期额外平仓也收费，ledger.csv 的 turnover 含该项，exit_turnover 是其中的平仓部分。
- positions.csv 中 traded_cash_signed 是调仓日带符号成交额，正为买入。liquidation_shares 仅记录样本末额外平仓股数。ledger.csv 的 target_net、target_gross 与 sector_A 至 sector_D 分别标明净、总名义及各行业目标净敞口。期末现金可从交易前现金减带符号成交额、成本、借券和终止平仓额复算。名义约束只在重新建仓时检查，期间价格会带来漂移。
- 配置见 config.json。执行 python3 A.py --check 独立自检，执行 python3 A.py 以相同配置重建文件。输出写入当前目录的 results_A，同名文件将被更新。
""", encoding="utf-8")
    print(report)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--dev", action="store_true", help="仅生成开发期数据，写入 results_A_dev/")
    mode.add_argument("--check", action="store_true", help="仅运行内置测试")
    args = parser.parse_args()
    main(check_only=args.check, dev_only=args.dev)
