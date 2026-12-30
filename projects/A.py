"""项目 A。运行 python3 A.py，在当前工作目录生成 results_A/。

只用标准库，所有价格均为教学模拟。先用 python3 A.py --dev 生成开发期账本，
冻结方案后再跑全程。可用 python3 A.py --check 只跑自检。
复核时从 ledger.csv 的两条净收益序列出发，按持有期配对后再比较。
"""
import argparse
import csv
import json
import math
from decimal import Decimal
from pathlib import Path
from random import Random
from statistics import mean

SEED, DAYS, START, TEST = 2027, 637, 20, 320
HOLD, FEE, SLIP, BORROW = 5, 0.5, 1.0, 0.1  # 费率均用 bp，每天按期初空头名义计借券费
SECTORS = "ABCD"
ASSETS = [f"{sector}{i}" for sector in SECTORS for i in range(5)]
OUT = Path("results_A")
DEV_END = TEST - HOLD - 2  # 开发期最后一条每日信号，必须在第 TEST 日前退出
END = DAYS - HOLD - 2
DEV = list(range(START, DEV_END+1, HOLD))
OOS = list(range(TEST, END+1, HOLD))
BPS = 10000
DRAWDOWN_LIMIT = 0.15
N_SHUFFLE = 100
BLOCK = 4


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
    """同分按代码升序。组内同分空置该组预算，全市场用相同总敞口在全部合格股中排序。"""
    if any(a not in ASSETS or v is None or not math.isfinite(v) for a, v in z.items()):
        raise ValueError("请先检查证券代码与得分，缺信号的股票不参与排序")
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
    if any(v is None or not math.isfinite(v) for col in (x, y) for v in col):
        raise ValueError("得分和收益必须完整且有限，先核对样本和结算")
    if min(len(set(x)), len(set(y))) < 2:
        return None
    m = (len(x)+1)/2
    a, b = ([r-m for r in ranks(v)] for v in (x, y))
    return sum(i*j for i, j in zip(a, b))/math.sqrt(sum(i*i for i in a)*sum(j*j for j in b))


def opening(p, day, asset):
    if (day, asset) not in p:
        raise ValueError(f"缺少第 {day} 日 {asset} 的开盘价，停止核账，不能按未来有无报价重选")
    return p[day, asset][0]


def day_report(p, t):
    z = scores(p, t)
    by_sector = groups(z)
    ids = [a for g in by_sector for a in g]
    # 未来收益只供评价。缺成交价立即报错，绝不按未来可得性重新选股。
    exit_day = t + 1 + HOLD
    y = {a: (opening(p, exit_day, a)/opening(p, t+1, a)-1)*BPS for a in ids}
    def ic(g):
        return rank_ic([z[a] for a in g], [y[a] for a in g])
    valid = [ic(g) for g in by_sector if ic(g) is not None]
    def spread(neutral):
        w = weights(z, neutral)
        return sum(w[a]*y[a] for a in ids)
    label = "test" if t >= TEST else ("dev" if exit_day < TEST else "purged")
    return [t, t+1, exit_day, label, len(ids), " ".join(sorted(set(ASSETS)-set(ids))),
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
        exit_day = t + 1 + HOLD
        for a in ASSETS:
            if not w[a] and not shares.get(a):
                continue
            entry = opening(p, t+1, a)
            # 调仓时已平掉的旧仓，无需再等五天后的报价。
            exit_price = opening(p, exit_day, a) if w[a] or (exit_day, a) in p else None
            old_units = shares.get(a, 0)
            before = old_units*entry
            target = old_nav*w[a]
            units = target/entry
            delta = target-before
            cash -= delta
            if units:
                gross += units*(exit_price-entry)
                new[a] = units
            turnover += abs(delta)
            short += max(0, -target)
            if last_period and units:
                cash += units*exit_price
                liquidation += abs(units*exit_price)
            if positions is not None:
                positions.append([t, a, z.get(a), entry, exit_price, before/old_nav, w[a],
                                  old_units, units, delta, -units if last_period else 0])
        cost = (turnover+liquidation)*(FEE+SLIP)*fee_mult/BPS
        borrow = short*BORROW*HOLD/BPS
        cash -= cost+borrow
        shares = {} if last_period else new
        nav = cash + sum(q*opening(p, exit_day, a) for a, q in shares.items())
        assert math.isclose(nav, old_nav+gross-cost-borrow, abs_tol=1e-6)
        if nav <= 0:
            raise ValueError("账户净值非正")
        exposure = {f"sector_{s}": sum(w[a] for a in w if a[0] == s) for s in SECTORS}
        ledger.append(dict(signal_day=t, entry=t+1, exit=exit_day, initial_nav=old_nav,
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
        # 按账本十进制金额算回撤，避免 1-85/100 被判为超过 15%。
        loss = 1 - Decimal(str(row["end_nav"])) / Decimal(str(peak))
        worst = max(worst, float(loss))
    return worst


def interval(values):
    """每次循环抽取连续四期，拼满原长度。比较两种规则时先逐期相减。"""
    if not values or not all(map(math.isfinite, values)):
        raise ValueError("区间估计需要非空且有限的逐期收益")
    rng = Random(SEED+1)
    means = []
    n = len(values)
    for _ in range(1000):
        sample = []
        while len(sample) < n:
            start = rng.randrange(n)
            sample.extend(values[(start+j) % n] for j in range(BLOCK))
        means.append(sum(sample[:n])/n)
    means.sort()
    return means[24], means[974]


def dump(folder, name, columns, rows):
    with (folder/name).open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(columns)
        writer.writerows(rows)


def checks(rows, p):
    assert max(DEV)+1+HOLD < TEST == min(OOS)
    assert day_report(p, DEV_END)[2:4] == [TEST-1, "dev"]
    assert day_report(p, DEV_END+1)[2:4] == [TEST, "purged"]
    assert day_report(p, TEST)[3] == "test"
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
    assert one[-1]["exit_turnover"] > 0 and one[-1]["end_cash"] == one[-1]["end_nav"]
    assert interval([1, 2, 3, 4]) == (2.5, 2.5)  # 四期恰好一块，循环起点不影响均值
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
                  confidence_blocks=[BLOCK], confidence_repeats=1000)
    # 开发模式在首个测试信号日之前截断，不生成该日及以后的行情或标签。
    folder = Path("results_A_dev") if dev_only else OUT
    if dev_only:
        config.update(days=TEST, last_signal=DEV_END, dev_only=True)
    rows = synthetic(config["days"])
    p = panel(rows)
    if not dev_only:
        checks(rows, p)
    if check_only:
        print("A 自检通过")
        return
    folder.mkdir(exist_ok=True)
    (folder/"config.json").write_text(json.dumps(config, indent=2)+"\n", encoding="utf-8")
    write_contract(folder, config["last_signal"])
    dump(folder, "market.csv", ["day", "asset", "open", "close", "close_available_day"], rows)
    dump(folder, "daily_ic.csv", ["signal_day", "entry", "exit", "split", "n", "excluded",
                           "rank_ic", "mean_sector_ic", "sector_spread_bp", "global_spread_bp"],
         [day_report(p, t) for t in range(START, config["last_signal"]+1)])
    ledger_rows, position_rows, results = [], [], {}
    phases = [("dev", DEV)] if dev_only else [("dev", DEV), ("test", OOS)]
    for split, dates in phases:
        for label, neutral in [("sector", True), ("global", False)]:
            positions = []
            run = simulate(p, dates, neutral, positions=positions)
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
    report = decision(p, results["test", "sector"], results["test", "global"])
    (folder/"decision.md").write_text(report, encoding="utf-8")
    print(f"已导出留出期账本到 {folder}。请先复核 ledger.csv，再打开 decision.md。")


def decision(p, candidate, base):
    """同一持有期内配对，现金基准每期净收益为零。"""
    def periods(rows):
        return [(r["entry"], r["exit"]) for r in rows]

    assert periods(candidate) == periods(base)
    net = series(candidate)
    diff = [a-b for a, b in zip(net, series(base))]
    shuffled_net, shuffled_turnover = [], []
    for j in range(N_SHUFFLE):
        shuffled = simulate(p, OOS, rng=Random(SEED+2+j))
        shuffled_net.append(mean(series(shuffled)))
        shuffled_turnover.append(mean(r["turnover"] for r in shuffled))

    def fmt(v):
        lo, hi = interval(v)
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
    return f"""# A01 模拟评审

**建议**　{status}。本次只有合成数据，结论限于流程验证。

**主比较**　留出期共 {len(candidate)} 个不重叠的五日持有期。净收益按期取算术平均，基准为无息现金。换手按买卖金额合计，回撤只看持有期末。

| 规则 | 每期净收益与 95% 区间（bp） | 平均换手 | 最大回撤 |
|---|---:|---:|---:|
| 无息现金 | 0 | 0 | 0 |
| 行业内 | {summary(candidate)} |
| 全市场 | {summary(base)} |

**配对净差**　同一期的行业内净收益减全市场净收益，平均为 {fmt(diff)} bp。各区间均按连续 {BLOCK} 期循环分块重抽，假定序列近似平稳且相关性随间隔衰减。短样本下这些区间只作近似参考。

**负对照**　每个调仓日只打乱行业内的得分，再算持仓与成本。{N_SHUFFLE} 次模拟的平均净收益为 {mean(shuffled_net):+.2f} bp，平均换手为 {mean(shuffled_turnover):.3f}。打乱也改变了交易成本，不能把收益差全归因于选股。

**决策与局限**　通过条件是行业内相对现金的区间下限高于零，且最大回撤不超过 {DRAWDOWN_LIMIT:.0%}。下一批独立数据应核查开盘能否按目标金额成交，若成交不足，按实际成交重算费用和净收益。看过本次结果再调参只能算探索。
"""


def write_contract(folder, last_signal):
    (folder/"data_contract.md").write_text(f"""# 数据与执行约定

- market.csv 按模拟交易日和证券编号记录开收盘价，日期从零开始，编号首字母是行业。D4 在第 45 日上市。收盘价须等到 close_available_day 才可使用。无分红、拆分、退市或停牌。
- daily_ic.csv 按每日信号记录排名相关与毛收益。用当日和 20 日前已发布的收盘价打分，缺任一端点就排除。收益从次日开盘算到第六日开盘。本次最后一条每日信号在第 {last_signal} 日。开发期必须在第 {TEST} 日前退出，最后可用第 {DEV_END} 日信号。完整输出把第 {DEV_END+1} 至 {TEST-1} 日信号标为 purged，仅用于排错。
- 每个合格行业至少两只股票。行业内按分数升序排，同分按代码升序，空首只、多末只。多空预算各一倍净值，按合格行业等分，全组同分则空置该组预算。全市场对照匹配实际多空总敞口和持股数，在全部合格股票中排序，包括组内同分的行业。
- ledger.csv 每隔五日换仓。开发段和留出段分别从第 {START} 日和第 {TEST} 日信号开始，各以 100 万空仓启动，段末清仓。按交易前净值定目标，假设按开盘价足额成交，允许分数股。缺少必要开盘价即终止，不按事后成交条件重选。
- 每元成交收 {FEE} bp 费用和 {SLIP} bp 滑点，按期初空头名义每天收 {BORROW} bp 借券费，假设借券充足、现金与融资利率为零。turnover 含末期额外清仓，exit_turnover 是其中的清仓部分。target_net、target_gross 和 sector_A 至 sector_D 记录目标敞口，期间实际权重会漂移。
- positions.csv 只列旧仓或新仓非零的证券。entry、exit 在这里是开盘价，在 ledger.csv 里是日期。traded_cash_signed 为带符号调仓额，正为买入。期末现金等于期初现金减去带符号调仓额、费用、借券费和清仓额。清仓额为 liquidation_shares 乘退出价，求交易费用时按每笔绝对值计。
- 参数见 config.json。python3 A.py --dev 只导出开发期，python3 A.py --check 只做自检，python3 A.py 生成完整结果。重跑会覆盖同名输出。
""", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--dev", action="store_true", help="仅生成开发期数据，写入 results_A_dev/")
    mode.add_argument("--check", action="store_true", help="仅运行内置测试")
    args = parser.parse_args()
    main(check_only=args.check, dev_only=args.dev)
