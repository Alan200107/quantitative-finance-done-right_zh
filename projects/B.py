"""项目 B · 在同一条订单流上回放做市报价。

运行 python3 projects/B.py，报告与逐笔账本写到当前目录的 results_B/。
可用 --seed 2027 --events 2000 更换种子和事件数。仅依赖标准库。
所有价格与现金内部以厘计，1000 厘 = 1 元。每笔一股，成交方位由客户视角描述。
"""
import argparse
import csv
from dataclasses import asdict, dataclass
from pathlib import Path
from random import Random

FEE = 1
EXIT_HALF = 10
START = 100_000


@dataclass(frozen=True)
class Policy:
    name: str
    half: int   # 半价差（厘）
    skew: int   # 每多一股，报价中心下移几厘
    limit: int  # 双向库存绝对上限


POLICIES = [
    Policy("fixed", 10, 0, 6),
    Policy("wide", 20, 0, 6),
    Policy("skew", 10, 1, 6),
    Policy("skew_tight", 10, 1, 3),
]
INFORMED_RATE = 0.20


@dataclass(frozen=True)
class Event:
    event: int
    side: int           # 客户买 +1，客户卖 -1
    type_u: float       # 小于知情者比例时，模拟中判为知情者
    fill_u: float       # 各策略共用同一次均匀抽样


def generate(seed, count):
    rng = Random(seed)
    return [Event(t, rng.choice((-1, 1)), rng.random(), rng.random())
            for t in range(1, count+1)]


def quote(policy, mid, inventory):
    """策略只看到当前中间价及库存。None 表示该侧受限制，不能成交。"""
    shift = max(-5, min(5, policy.skew*inventory))
    center = mid-shift
    bid = center-policy.half if inventory < policy.limit else None
    ask = center+policy.half if inventory > -policy.limit else None
    return bid, ask


def probability(informed, distance):
    """人为指定的成交曲线。报价越远，普通客户流失得越快。"""
    # 10 厘处的接受率分别为 9/10 和 3/20。整数厘先算分子，最后只除一次。
    num, den, slope = (9, 10, 80) if informed else (3, 20, 20)
    prob = num*(slope+10-distance)/(den*slope)
    return min(1.0, max(0.0, prob))


def replay(events, policy, fee=FEE):
    if not events:
        raise ValueError("至少需要一条订单事件才能计算成交率")
    cash = inventory = peak = drawdown = max_abs = 0
    fills = informed_fills = blocked = markout = carry = 0
    mid = START
    ledger = []
    for e in events:
        if ledger and e.event <= ledger[-1]["event"]:
            raise ValueError("事件号须严格递增，同一事件不能重复记账")
        if e.side not in (-1, 1) or not (0 <= e.type_u <= 1 and 0 <= e.fill_u <= 1):
            raise ValueError("客户方向须为 ±1，抽样值须在 [0, 1] 内")
        bid, ask = quote(policy, mid, inventory)
        # 当前报价已冻结，才揭示客户方向、成交与下一刻中间价。
        informed = e.type_u < INFORMED_RATE
        price = ask if e.side == 1 else bid
        enabled = price is not None
        prob = probability(informed, e.side*(price-mid)) if enabled else 0.0
        executed = e.fill_u < prob
        dq = -e.side if executed else 0
        movement = 40*e.side if informed else 0
        next_mid = mid+movement
        old_equity = cash + inventory*mid
        holding_pnl = inventory*movement
        fill_pnl = dq*(next_mid-price) if executed else 0
        cost = fee if executed else 0
        if executed:
            cash -= dq*price + cost
        inventory += dq
        equity = cash + inventory*next_mid
        assert abs(inventory) <= policy.limit
        assert equity-old_equity == holding_pnl+fill_pnl-cost
        fills += executed
        informed_fills += executed and informed
        blocked += not enabled
        markout += fill_pnl
        carry += holding_pnl
        max_abs = max(max_abs, abs(inventory))
        peak = max(peak, equity)
        drawdown = max(drawdown, peak-equity)
        ledger.append(dict(scenario="base", policy=policy.name, event=e.event,
                           mid=mid, bid=bid, ask=ask, side=e.side, informed=int(informed),
                           p_fill=prob, dq=dq, fill_price=price if executed else None,
                           fee=cost, mid_after=next_mid, inventory=inventory, cash=cash,
                           carry=holding_pnl, markout=fill_pnl, equity=equity))
        mid = next_mid

    # 最终按中间价向不利方向跨半价差平仓，每股再收一次手续费。
    terminal_dq = -inventory
    close_price = mid + (EXIT_HALF if terminal_dq > 0 else -EXIT_HALF)
    close_cost = abs(inventory)*(EXIT_HALF+fee)
    cash -= terminal_dq*close_price + abs(terminal_dq)*fee
    assert cash == carry + markout - fills*fee - close_cost
    ledger.append(dict(scenario="base", policy=policy.name, event="close",
                       mid=mid, bid=None, ask=None, side=None, informed=None, p_fill=None,
                       dq=terminal_dq, fill_price=close_price if terminal_dq else None,
                       fee=abs(terminal_dq)*fee, mid_after=mid, inventory=0, cash=cash,
                       carry=0, markout=-abs(terminal_dq)*EXIT_HALF, equity=cash))
    summary = dict(scenario="base", policy=policy.name, half=policy.half,
                   skew=policy.skew, limit=policy.limit, events=len(events),
                   fills=fills, blocked=blocked, fill_rate=fills/len(events),
                   informed_share=informed_fills/fills if fills else None,
                   mean_markout=markout/fills if fills else None,
                   max_abs_inventory=max_abs, max_drawdown=max(drawdown, peak-cash),
                   gross_markout=markout, old_inventory_pnl=carry,
                   trading_fees=fee*fills, close_cost=close_cost, net=cash)
    return summary, ledger


def check():
    # 已知客户买一股，随后中间价涨 40 厘。卖单本身亏 30，再付进出费用和强平价差。
    one = [Event(1, 1, 0.1, 0.0)]
    result, rows = replay(one, POLICIES[0])
    assert rows[0]["cash"] == START+10-FEE and rows[0]["inventory"] == -1
    assert result["gross_markout"] == -30 and result["net"] == -42
    assert rows[-1]["inventory"] == 0 and rows[-1]["cash"] == -42
    # 连续单方向冲击，库存到上限后阻断新增风险，反向单仍能减仓。
    for sign in (-1, 1):
        events = [Event(i, sign, 1.0, 0.0) for i in range(1, 6)]
        events.append(Event(6, -sign, 1.0, 0.0))
        result, rows = replay(events, POLICIES[-1])
        assert result["blocked"] == 2 and result["max_abs_inventory"] == 3
        assert rows[-2]["inventory"] == -2*sign
        zero_fee, _ = replay(events, POLICIES[-1], 0)
        assert zero_fee["net"]-result["net"] == (4+2)*FEE
    no_fill, _ = replay([Event(1, 1, 0.9, 0.99)], POLICIES[0])
    assert no_fill["net"] == 0 and no_fill["mean_markout"] is None
    assert generate(77, 10) == generate(77, 10)


def save(path, rows):
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def report(seed, n, table):
    intro = f"""# 做市报价复盘 · 模拟订单流

随机种子 {seed}，四种策略共用 {n} 个事件的客户方向、客户类型和成交抽样。
下表金额单位为厘，每股手续费 {FEE} 厘，最终平仓每股另跨 {EXIT_HALF} 厘半价差。
回撤按现金加库存市值的累计损益计算，以零为初始峰值，包含最终平仓。

| 方案 | 成交率 | 成交中知情占比 | 单笔成交后损益（费前） | 库存峰值 | 最大回撤 | 净损益 |
|---|---:|---:|---:|---:|---:|---:|"""
    lines = [intro]
    index = {}
    for r in table:
        index[r["policy"]] = r
        share = "无成交" if not r["fills"] else f"{r['informed_share']:.1%}"
        unit = "无成交" if not r["fills"] else f"{r['mean_markout']:.2f}"
        lines.append(f"| {r['policy']} | {r['fill_rate']:.1%} | {share} "
                     f"| {unit} | {r['max_abs_inventory']} | {r['max_drawdown']} | {r['net']} |")
    skew, tight = index["skew"], index["skew_tight"]
    lines.append(f"""
## 评审意见

保持报价偏移规则不变，从 skew 换到 skew_tight，库存上限从 {skew['limit']} 股降到 {tight['limit']} 股。
最大回撤从 {skew['max_drawdown']} 变为 {tight['max_drawdown']} 厘，净损益变化 {tight['net']-skew['net']:+d} 厘。
这条订单流无法证明收紧限额总能减小回撤。建议保留硬限额，在独立订单流上配对复测。

## 复核路径

- events.csv 中客户买卖等概率，知情者占比设为 {INFORMED_RATE:.0%}。知情者到达时中间价沿其交易方向变动 40 厘，即使没有成交。
- ledger.csv 先记录报价，再揭示客户方向和类型。close 行单独记录清仓，未计入日常成交率。
- summary.csv 的净损益等于旧仓损益加新成交贡献，扣除交易手续费与清仓成本。无成交时单笔统计留空。

成交概率由模拟器设定。客户方向、价格变化和到达时机不受策略影响，未模拟排队、延迟、融资或价格冲击。
""")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=2027)
    parser.add_argument("--events", type=int, default=2000)
    args = parser.parse_args()
    if args.events <= 0:
        parser.error("事件数必须为正")
    check()
    out = Path("results_B")
    out.mkdir(exist_ok=True)
    events = generate(args.seed, args.events)
    save(out/"events.csv", [asdict(e) for e in events])
    summary, ledger = [], []
    for policy in POLICIES:
        result, rows = replay(events, policy)
        summary.append(result)
        ledger.extend(rows)
    save(out/"ledger.csv", ledger)
    save(out/"summary.csv", summary)
    (out/"decision.md").write_text(report(args.seed, args.events, summary), encoding="utf-8")
    print("复核通过。请查看", out/"decision.md")


if __name__ == "__main__":
    main()
